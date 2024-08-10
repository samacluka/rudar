package com.mine.planning.controllers;

import com.mine.planning.models.entities.Answer;
import com.mine.planning.models.entities.Report;
import com.mine.planning.models.entities.Similarity;
import com.mine.planning.models.requests.DeleteSimilaritiesAndAnswersRequest;
import com.mine.planning.services.entities.AnswersService;
import com.mine.planning.services.entities.ReportsService;
import com.mine.planning.services.entities.SimilaritiesService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/similarities")
public class SimilaritiesController {

    @Autowired
    ReportsService reportsService;

    @Autowired
    SimilaritiesService similaritiesService;

    @Autowired
    AnswersService answersService;

    @GetMapping
    public ResponseEntity<Report> getReportResults(@RequestParam("report_id") Long reportId){
        Report report = reportsService.getById(reportId);
        report.setBlocks(null);
        List<Similarity> similarities = similaritiesService.getByReportId(reportId);
        List<Answer> answers = answersService.getByReportId(reportId);
        report.setSimilarities(similarities);
        report.setAnswers(answers);
        return new ResponseEntity<>(report, HttpStatus.OK);
    }

    @PostMapping
    public ResponseEntity<List<Similarity>> saveResults(@RequestBody List<Similarity> similarity) {
        similarity = similaritiesService.saveSimilarities(similarity);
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
