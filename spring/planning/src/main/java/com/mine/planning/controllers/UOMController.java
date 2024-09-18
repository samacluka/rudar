package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BaseController;
import com.mine.planning.models.entities.UOM;
import com.mine.planning.services.entities.UOMsService;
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
