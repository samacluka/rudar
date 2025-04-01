package com.rudar.missioncontrol.controllers;

import com.rudar.missioncontrol.controllers.base.BaseController;
import com.rudar.missioncontrol.models.entities.Expression;
import com.rudar.missioncontrol.services.entities.ExpressionsService;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/expressions")
public class ExpressionController extends BaseController<Expression> {

    ExpressionController(ExpressionsService expressionsService){
        super(expressionsService);
    }

}
