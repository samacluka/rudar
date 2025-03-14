package com.rudar.missioncontrol.controllers;

import com.rudar.missioncontrol.controllers.base.BaseController;
import com.rudar.missioncontrol.models.entities.Dimension;
import com.rudar.missioncontrol.services.entities.DimensionsService;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/dimensions")
public class DimensionController extends BaseController<Dimension> {

    DimensionController(DimensionsService dimensionsService){
        super(dimensionsService);
    }

}
