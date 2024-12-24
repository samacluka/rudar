package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BTRController;
import com.mine.planning.models.entities.Similarity;
import com.mine.planning.services.entities.*;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/similarities")
public class SimilarityController extends BTRController<Similarity> {

    SimilaritiesService similaritiesService;

    SimilarityController(SimilaritiesService similaritiesService){
        super(similaritiesService);
        this.similaritiesService = similaritiesService;
    }

    @GetMapping("/getByPromptAndReportId/{promptId}/{reportId}")
    public ResponseEntity<List<Similarity>> getNonDeletedByReportId(@PathVariable Long promptId, @PathVariable Long reportId) {
        if(promptId == null || reportId == null) return ResponseEntity.badRequest().build();
        List<Similarity> entity = similaritiesService.getNonDeletedByPromptAndReportId(promptId, reportId);
        return entity != null ? ResponseEntity.ok(entity) : ResponseEntity.notFound().build();
    }

}
