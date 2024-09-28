package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BaseController;
import com.mine.planning.models.entities.ReportParameter;
import com.mine.planning.services.entities.ReportParametersService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/reportParameters")
public class ReportParameterController extends BaseController<ReportParameter> {

    private final ReportParametersService reportParametersService;

    ReportParameterController(ReportParametersService reportParametersService){
        super(reportParametersService);
        this.reportParametersService = reportParametersService;
    }

    @PostMapping("/toggleVerified")
    public ResponseEntity<Boolean> toggleVerified(@RequestBody Long id) {
        if(id == null) return ResponseEntity.badRequest().build();
        Boolean success = reportParametersService.toggleVerified(id);
        return ResponseEntity.ok(success);
    }

}
