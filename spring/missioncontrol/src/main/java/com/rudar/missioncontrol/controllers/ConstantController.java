package com.rudar.missioncontrol.controllers;

import com.rudar.missioncontrol.controllers.base.BaseController;
import com.rudar.missioncontrol.models.entities.Constant;
import com.rudar.missioncontrol.services.entities.ConstantsService;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/constants")
public class ConstantController extends BaseController<Constant> {

    ConstantController(ConstantsService constantsService){
        super(constantsService);
    }

}
