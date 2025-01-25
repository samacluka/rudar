package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BaseController;
import com.mine.planning.models.entities.DataType;
import com.mine.planning.services.entities.DataTypesService;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/dataTypes")
public class DataTypeController extends BaseController<DataType> {

    DataTypeController(DataTypesService dataTypesService){
        super(dataTypesService);
    }

}
