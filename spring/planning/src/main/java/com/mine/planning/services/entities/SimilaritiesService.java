package com.mine.planning.services.entities;

import com.mine.planning.mappers.SimilarityRowMapper;
import com.mine.planning.models.entities.Similarity;
import com.mine.planning.repositories.SimilaritiesRepository;
import com.mine.planning.services.entities.base.BTRServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.Collections;
import java.util.List;

@Service
public class SimilaritiesService extends BTRServiceImpl<Similarity, SimilaritiesRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(SimilaritiesService.class);

    @Autowired
    private JdbcTemplate db;

    public List<Similarity> getNonDeletedByPromptAndReportId(Long promptId, Long reportId) {
        String sql = """
            SELECT
                s.*,
                b.page_number AS block_page_number,
                b.text AS block_text,
                b.hash AS block_hash
            FROM similarities s
            LEFT JOIN blocks b ON s.block_id = b.id AND b.deleted_at IS NULL
            LEFT JOIN prompts p ON s.prompt_id = p.id
            WHERE s.deleted_at IS NULL AND s.prompt_id = ? AND b.report_id = ?
            ORDER BY p.order_number, s.relatedness DESC
        """;

        try {
            return db.query(sql, new SimilarityRowMapper(), promptId, reportId);
        } catch(DataAccessException e){
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }

}