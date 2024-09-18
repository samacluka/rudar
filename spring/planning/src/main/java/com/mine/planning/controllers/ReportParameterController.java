package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BaseController;
import com.mine.planning.models.entities.ReportParameter;
import com.mine.planning.services.entities.ReportParametersService;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/reportParameters")
public class ReportParameterController extends BaseController<ReportParameter> {

    private ReportParametersService reportParametersService;

    ReportParameterController(ReportParametersService reportParametersService){
        super(reportParametersService);
    }

}
