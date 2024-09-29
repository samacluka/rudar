package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BaseController;
import com.mine.planning.models.entities.Expression;
import com.mine.planning.services.entities.ExpressionsService;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/expressions")
public class ExpressionController extends BaseController<Expression> {

    ExpressionController(ExpressionsService expressionsService){
        super(expressionsService);
    }

}
