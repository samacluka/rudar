package com.rudar.missioncontrol.controllers;

import com.rudar.missioncontrol.controllers.base.BaseController;
import com.rudar.missioncontrol.models.entities.DataType;
import com.rudar.missioncontrol.services.entities.DataTypesService;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/dataTypes")
public class DataTypeController extends BaseController<DataType> {

    DataTypeController(DataTypesService dataTypesService){
        super(dataTypesService);
    }

}
