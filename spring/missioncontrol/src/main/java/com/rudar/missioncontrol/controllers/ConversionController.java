package com.rudar.missioncontrol.controllers;

import com.rudar.missioncontrol.controllers.base.BaseController;
import com.rudar.missioncontrol.models.entities.Conversion;
import com.rudar.missioncontrol.services.entities.ConversionsService;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/conversions")
public class ConversionController extends BaseController<Conversion> {

    ConversionController(ConversionsService conversionsService){
        super(conversionsService);
    }

}
