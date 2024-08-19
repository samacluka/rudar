package com.mine.planning.controllers;

import com.mine.planning.models.entities.Answer;
import com.mine.planning.models.entities.Report;
import com.mine.planning.models.entities.ReportParameter;
import com.mine.planning.models.entities.Similarity;
import com.mine.planning.models.requests.DeleteSimilaritiesAndAnswersRequest;
import com.mine.planning.services.entities.AnswersService;
import com.mine.planning.services.entities.ReportParametersService;
import com.mine.planning.services.entities.ReportsService;
import com.mine.planning.services.entities.SimilaritiesService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.Collections;
import java.util.List;
import java.util.function.Function;
import java.util.stream.Collectors;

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

    @GetMapping
    public ResponseEntity<Report> getReportResults(@RequestParam("report_id") Long reportId){
        Report report = reportsService.getById(reportId);
        if(report == null) return ResponseEntity.internalServerError().build();
        report.setBlocks(null);
        List<Similarity> similarities = similaritiesService.getByReportId(reportId);
        List<Answer> answers = answersService.getByReportId(reportId);
        List<ReportParameter> reportParameters = reportParametersService.getByReportIds(Collections.singletonList(reportId));
        report.setSimilarities(similarities);
        report.setAnswers(answers);
        report.setReportParameters(reportParameters.stream().collect(Collectors.toMap(ReportParameter::getParameterId, Function.identity(), (newValue, oldValue) -> newValue)));
        return new ResponseEntity<>(report, HttpStatus.OK);
    }

    @PostMapping
    public ResponseEntity<List<Similarity>> saveResults(@RequestBody List<Similarity> similarity) {
        similarity = similaritiesService.save(similarity);
        if(similarity != null) {
            return new ResponseEntity<>(similarity, HttpStatus.OK);
        }
        else {
            return new ResponseEntity<>(HttpStatus.INTERNAL_SERVER_ERROR);
        }
    }

    @DeleteMapping
    public ResponseEntity<Void> deleteSimilarities(@RequestBody DeleteSimilaritiesAndAnswersRequest request){
        if(request.getAnswerId() != null) {
            answersService.deleteById(request.getAnswerId(), Boolean.FALSE);
        }

        if(request.getSimilarityIds() != null && !request.getSimilarityIds().isEmpty()) {
            similaritiesService.deleteByIds(request.getSimilarityIds(), Boolean.FALSE);
        }

        return new ResponseEntity<>(HttpStatus.OK);
    }

}
