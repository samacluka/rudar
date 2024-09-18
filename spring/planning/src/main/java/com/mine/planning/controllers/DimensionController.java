package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BaseController;
import com.mine.planning.models.entities.Dimension;
import com.mine.planning.services.entities.DimensionsService;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/dimensions")
public class DimensionController extends BaseController<Dimension> {

    DimensionController(DimensionsService dimensionsService){
        super(dimensionsService);
    }

}
