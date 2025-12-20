package com.rudar.missioncontrol.services.search;

import java.io.IOException;
import java.time.DayOfWeek;
import java.time.LocalDate;
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.locks.ReentrantLock;

import org.apache.lucene.analysis.Analyzer;
import org.apache.lucene.document.Document;
import org.apache.lucene.document.Field;
import org.apache.lucene.document.LongPoint;
import org.apache.lucene.document.StoredField;
import org.apache.lucene.document.TextField;
import org.apache.lucene.index.DirectoryReader;
import org.apache.lucene.index.IndexReader;
import org.apache.lucene.index.IndexWriter;
import org.apache.lucene.index.IndexWriterConfig;
import org.apache.lucene.queryparser.classic.MultiFieldQueryParser;
import org.apache.lucene.search.BooleanClause;
import org.apache.lucene.search.BooleanQuery;
import org.apache.lucene.search.IndexSearcher;
import org.apache.lucene.search.Query;
import org.apache.lucene.search.ScoreDoc;
import org.apache.lucene.search.TopDocs;
import org.apache.lucene.store.Directory;
import org.apache.lucene.queryparser.classic.ParseException;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.scheduling.annotation.Async;
import org.springframework.stereotype.Service;

import com.rudar.missioncontrol.models.lucene.SearchResult;
import com.rudar.missioncontrol.models.responses.ListResponse;
import com.rudar.missioncontrol.models.entities.Block;
import com.rudar.missioncontrol.models.entities.Report;
import com.rudar.missioncontrol.services.entities.BlockService;
import com.rudar.missioncontrol.services.entities.ReportsService;

import lombok.RequiredArgsConstructor;

@Service
@RequiredArgsConstructor
public class LuceneIndexService {

    private static final Logger LOG = LoggerFactory.getLogger(LuceneIndexService.class);

    private final ReportsService reportsService;
    private final BlockService blocksService;
    private final Directory directory;
    private final Analyzer analyzer;
    private final ReentrantLock indexLock = new ReentrantLock();

    @Async
    public void indexReport(Long reportId) {
        try {
            indexLock.lock();
            Report report = reportsService.getById(reportId);
            if(report == null || report.getDeletedAt() != null) {
                LOG.info("Failed to index. Could not find (non-deleted) report by id {}", reportId);
                return;
            }
            
            List<Block> blocks = blocksService.getNonDeletedByReportId(reportId);

            IndexWriterConfig config = new IndexWriterConfig(analyzer);
            try (IndexWriter writer = new IndexWriter(directory, config)) {
                // Delete existing documents for this report
                writer.deleteDocuments(LongPoint.newExactQuery("reportId", reportId));
                
                // Add new documents
                for (Block block : blocks) {
                    Document doc = new Document();
                    doc.add(new LongPoint("reportId", reportId));
                    doc.add(new StoredField("reportId", reportId));
                    doc.add(new TextField("reportName", report.getName(), Field.Store.YES));
                    doc.add(new TextField("content", block.getText() != null ? block.getText() : "", Field.Store.YES));
                    doc.add(new StoredField("blockId", block.getId()));
                    writer.addDocument(doc);
                }
                writer.commit();
            }
        }catch (Exception e) {
            LOG.error("Indexing failed for report: {}", reportId, e);
        } finally {
            indexLock.unlock();
        }
    }

    public void optimizeIndex() {
        try {
            indexLock.lock();
            try (IndexWriter writer = new IndexWriter(directory, new IndexWriterConfig(analyzer))) {
                writer.deleteUnusedFiles();
                if (LocalDate.now().getDayOfWeek() == DayOfWeek.MONDAY) {
                    writer.forceMerge(1);
                }
                writer.commit();
            }
        } catch (Exception e) {
            LOG.error("Failed to optimize lucene index", e);
        } finally {
            indexLock.unlock();
        }
    }
    
    public ListResponse<SearchResult> search(String queryStr, int page, int size) throws Exception {
        return search(queryStr, null, page, size);
    }

    public ListResponse<SearchResult> search(String queryStr, Integer reportId, int page, int size) throws Exception {
        try (IndexReader reader = DirectoryReader.open(directory)) {
            IndexSearcher searcher = new IndexSearcher(reader);
            MultiFieldQueryParser parser = new MultiFieldQueryParser(new String[]{"reportName", "content"}, analyzer);            
            Query query = getQuery(parser, queryStr, reportId);
            TopDocs topDocs = searcher.search(query, page * size + size);
            ScoreDoc[] hits = topDocs.scoreDocs;
            
            return new ListResponse<>(
                createResultList(searcher, hits, page, size),
                (int) topDocs.totalHits.value
            );
        } catch(ParseException e) {
            LOG.error("Failed to parse query string", e);
            return new ListResponse<>();
        }
    }

    private Query getQuery(MultiFieldQueryParser parser,
                            String queryStr,
                            Integer reportId) throws ParseException{
        Query query = parser.parse(queryStr);
            
        if (reportId != null) {
            Query reportIdQuery = LongPoint.newExactQuery("reportId", reportId);
            query = new BooleanQuery.Builder()
                .add(query, BooleanClause.Occur.MUST)
                .add(reportIdQuery, BooleanClause.Occur.MUST)
                .build();
        } 

        return query;
    }

    private List<SearchResult> createResultList(IndexSearcher searcher, ScoreDoc[] hits, int page, int size) {
        int start = page * size;
        int end = Math.min(start + size, hits.length);
        List<SearchResult> results = new ArrayList<>(end - start);
        
        for (int i = start; i < end; i++) {
            try {
                Document doc = searcher.doc(hits[i].doc);
                results.add(new SearchResult(
                    Long.parseLong(doc.get("reportId")),
                    doc.get("reportName"),
                    Long.parseLong(doc.get("blockId")),
                    doc.get("content")
                ));
            } catch(IOException e) {
                LOG.warn("Failed to read document", e);
            }
        }
        
        return results;
    }
}