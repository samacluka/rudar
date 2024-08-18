package com.mine.planning.controllers;

import com.mine.planning.models.entities.ReportParameter;
import com.mine.planning.services.entities.ReportParametersService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.ArrayList;
import java.util.List;

@RestController
@RequestMapping("/api/reportParameters")
public class ReportParameterController {

    @Autowired
    private ReportParametersService reportParametersService;

    @GetMapping
    public ResponseEntity<List<ReportParameter>> getReportParameter(@RequestParam("report_id") Long reportId) {
        List<ReportParameter> reportParameters = new ArrayList<>();
        try {
            reportParameters = reportParametersService.getReportParameters(reportId);
        } catch (Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok(reportParameters);
    }

    @PostMapping
    public ResponseEntity<List<ReportParameter>> setReportParameter(@RequestBody List<ReportParameter> reportParameters) {
        try {
            reportParameters = reportParametersService.save(reportParameters);
        } catch(Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok(reportParameters);
    }

    @DeleteMapping
    public ResponseEntity<Void> setMath(@RequestBody List<Long> ids) {
        try {
            reportParametersService.deleteByIds(ids, Boolean.FALSE);
        } catch(Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok().build();
    }
}
