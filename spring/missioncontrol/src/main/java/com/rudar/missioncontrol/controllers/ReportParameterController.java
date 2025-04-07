package com.rudar.missioncontrol.controllers;

import com.rudar.missioncontrol.controllers.base.BTRController;
import com.rudar.missioncontrol.models.entities.ReportParameter;
import com.rudar.missioncontrol.services.entities.ReportParametersService;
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

    @GetMapping(params = {"promptGroupId", "reportId"})
    public ResponseEntity<List<ReportParameter>> getByPromptGroup(@RequestParam(required = false) Long promptGroupId,
                                                                  @RequestParam(required = false) Long reportId) {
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
