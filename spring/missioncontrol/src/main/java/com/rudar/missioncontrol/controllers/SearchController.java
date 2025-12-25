package com.rudar.missioncontrol.controllers;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import com.rudar.missioncontrol.models.lucene.SearchResult;
import com.rudar.missioncontrol.models.responses.ListResponse;
import com.rudar.missioncontrol.services.search.LuceneIndexService;

import lombok.RequiredArgsConstructor;

@RestController
@RequestMapping("/api/search")
@RequiredArgsConstructor
public class SearchController {
    
    private final LuceneIndexService indexService;

    @PostMapping("/index/{reportId}")
    public ResponseEntity<String> indexReport(@PathVariable Long reportId) {
        try {
            indexService.indexReport(reportId);
            return ResponseEntity.ok("Indexing completed successfully");
        } catch (Exception e) {
            return ResponseEntity.status(500).body("Indexing failed: " + e.getMessage());
        }
    }

    @GetMapping("/query")
    public ResponseEntity<ListResponse<SearchResult>> search(
        @RequestParam String q,
        @RequestParam(required = false) Integer reportId,
        @RequestParam(defaultValue = "0") int page,
        @RequestParam(defaultValue = "10") int size
    ) {
        try {
            return ResponseEntity.ok(indexService.search(q, reportId, page, size));
        } catch (Exception e) {
            return ResponseEntity.status(500).body(ListResponse.empty(SearchResult.class));
        }
    }

}