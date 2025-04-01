package com.rudar.missioncontrol.controllers;

import com.rudar.missioncontrol.controllers.base.BTRController;
import com.rudar.missioncontrol.models.entities.Evaluation;
import com.rudar.missioncontrol.services.entities.EvaluationsService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/evaluations")
public class EvaluationController extends BTRController<Evaluation> {

    EvaluationsService evaluationsService;

    EvaluationController(EvaluationsService evaluationsService){
        super(evaluationsService);
        this.evaluationsService = evaluationsService;
    }

    @PostMapping("/toggleVerified")
    public ResponseEntity<Boolean> toggleVerified(@RequestBody Long id) {
        if(id == null) return ResponseEntity.badRequest().build();
        Boolean success = evaluationsService.toggleVerified(id);
        return ResponseEntity.ok(success);
    }

}
