package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BaseController;
import com.mine.planning.models.entities.Evaluation;
import com.mine.planning.models.entities.Report;
import com.mine.planning.models.filters.ListQuery;
import com.mine.planning.services.entities.EvaluationsService;
import com.mine.planning.services.entities.ReportsService;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/evaluations")
public class EvaluationController extends BaseController<Evaluation> {

    EvaluationsService evaluationsService;
    ReportsService reportsService;

    EvaluationController(EvaluationsService evaluationsService, ReportsService reportsService){
        super(evaluationsService);
        this.evaluationsService = evaluationsService;
        this.reportsService = reportsService;
    }

    @PostMapping("evaluate")
    public ResponseEntity<List<Report>> evaluate(@RequestBody List<Report> reports){
        reportsService.save(reports);
        reports = reportsService.evaluate(reports);
        return new ResponseEntity<>(reports, HttpStatus.OK);
    }

    @PostMapping("evaluate/all")
    public ResponseEntity<Void> evaluate(@RequestBody ListQuery request){
        reportsService.evaluateAll(request);
        return ResponseEntity.ok().build();
    }

}
