package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BaseController;
import com.mine.planning.models.entities.Step;
import com.mine.planning.services.entities.StepsService;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/steps")
public class StepController extends BaseController<Step> {

    StepController(StepsService stepsService){
        super(stepsService);
    }

}
