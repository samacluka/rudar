package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BaseController;
import com.mine.planning.models.entities.Parameter;
import com.mine.planning.services.entities.ParametersService;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/parameters")
public class ParameterController extends BaseController<Parameter> {

    ParametersService parametersService;

    ParameterController(ParametersService parametersService){
        super(parametersService);
    }

}
