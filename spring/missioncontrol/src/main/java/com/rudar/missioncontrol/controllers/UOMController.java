package com.rudar.missioncontrol.controllers;

import com.rudar.missioncontrol.controllers.base.BaseController;
import com.rudar.missioncontrol.models.entities.UOM;
import com.rudar.missioncontrol.services.entities.UOMsService;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/uoms")
public class UOMController extends BaseController<UOM> {


    private UOMsService uomsService;

    UOMController(UOMsService uomsService){
        super(uomsService);
    }

}
