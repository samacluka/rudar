package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BaseController;
import com.mine.planning.models.entities.ReportParameter;
import com.mine.planning.services.entities.ReportParametersService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/reportParameters")
public class ReportParameterController extends BaseController<ReportParameter> {

    private ReportParametersService reportParametersService;

    ReportParameterController(ReportParametersService reportParametersService){
        super(reportParametersService);
    }

    @GetMapping("/byReportId")
    public ResponseEntity<List<ReportParameter>> getAllByReportId(@RequestParam("report_id") Long reportId) {
        List<ReportParameter> reportParameters;
        try {
            reportParameters = reportParametersService.getReportParameters(reportId);
        } catch (Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok(reportParameters);
    }
}
