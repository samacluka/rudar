package com.rudar.missioncontrol.controllers;

import com.rudar.missioncontrol.controllers.base.BaseController;
import com.rudar.missioncontrol.models.entities.Step;
import com.rudar.missioncontrol.services.entities.StepsService;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/steps")
public class StepController extends BaseController<Step> {

    StepController(StepsService stepsService){
        super(stepsService);
    }

}
