package com.mine.planning.controllers;

import com.mine.planning.models.entities.Report;
import com.mine.planning.services.entities.*;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/similarities")
public class SimilarityController {

    @Autowired
    AnswersService answersService;

    @Autowired
    SimilaritiesService similaritiesService;

    @Autowired
    ReportsService reportsService;

    @Autowired
    ReportParametersService reportParametersService;

    @Autowired
    EvaluationsService evaluationsService;

    @GetMapping
    public ResponseEntity<Report> getReportResults(@RequestParam("report_id") Long reportId){
        Report report = reportsService.getById(reportId);
        if(report == null) return ResponseEntity.internalServerError().build();

        report.setSimilarities( similaritiesService.getNonDeletedByReportId(reportId) );
        report.setAnswers( answersService.getNonDeletedByReportId(reportId) );
        report.setReportParametersMap( reportParametersService.getNonDeletedByReportId(reportId) );
        report.setEvaluationsMap( evaluationsService.getNonDeletedByReportId(reportId) );

        return new ResponseEntity<>(report, HttpStatus.OK);
    }

}
