package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BTRController;
import com.mine.planning.models.entities.ReportParameter;
import com.mine.planning.services.entities.ReportParametersService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/reportParameters")
public class ReportParameterController extends BTRController<ReportParameter> {

    private final ReportParametersService reportParametersService;

    ReportParameterController(ReportParametersService reportParametersService){
        super(reportParametersService);
        this.reportParametersService = reportParametersService;
    }

    @GetMapping("/byPromptGroupAndReportId/{promptGroupId}/{reportId}")
    public ResponseEntity<List<ReportParameter>> getByPromptGroup(@PathVariable Long promptGroupId, @PathVariable Long reportId) {
        List<ReportParameter> entities = reportParametersService.getByPromptGroupAndReportId(promptGroupId, reportId);
        return ResponseEntity.ok(entities);
    }

    @PostMapping("/toggleVerified")
    public ResponseEntity<Boolean> toggleVerified(@RequestBody Long id) {
        if(id == null) return ResponseEntity.badRequest().build();
        Boolean success = reportParametersService.toggleVerified(id);
        return ResponseEntity.ok(success);
    }

}
