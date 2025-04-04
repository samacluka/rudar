package com.rudar.missioncontrol.controllers;

import com.rudar.missioncontrol.controllers.base.BTRController;
import com.rudar.missioncontrol.models.entities.Similarity;
import com.rudar.missioncontrol.services.entities.SimilaritiesService;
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

    @GetMapping(params = {"promptId", "reportId"})
        public ResponseEntity<List<Similarity>> getNonDeletedByReportId(@RequestParam Long promptId,
                                                                        @RequestParam Long reportId) {
        if(promptId == null || reportId == null) return ResponseEntity.badRequest().build();
        List<Similarity> entity = similaritiesService.getNonDeletedByPromptAndReportId(promptId, reportId);
        return entity != null ? ResponseEntity.ok(entity) : ResponseEntity.notFound().build();
    }

}
