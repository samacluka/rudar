package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BaseController;
import com.mine.planning.models.entities.Constant;
import com.mine.planning.services.entities.ConstantsService;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/constants")
public class ConstantController extends BaseController<Constant> {

    ConstantController(ConstantsService constantsService){
        super(constantsService);
    }

}
