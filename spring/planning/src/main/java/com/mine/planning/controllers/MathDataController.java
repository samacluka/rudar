package com.mine.planning.controllers;

import com.mine.planning.models.grouped.MathData;
import com.mine.planning.services.entities.ConstantsService;
import com.mine.planning.services.entities.DataTypesService;
import com.mine.planning.services.entities.ExpressionsService;
import com.mine.planning.services.entities.ParametersService;
import com.mine.planning.utils.ExpressionsUtil;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/mathData")
public class MathDataController {

    @Autowired
    private DataTypesService dataTypesService;

    @Autowired
    private ConstantsService constantsService;

    @Autowired
    private ParametersService parametersService;

    @Autowired
    private ExpressionsService expressionsService;

    @GetMapping
    public ResponseEntity<MathData> getMathData() {
        MathData mathData = new MathData();
        try {
            mathData.setFunctions(ExpressionsUtil.getMathFunctions());
            mathData.setDataTypes(dataTypesService.findAllWhereNotDeleted());
            mathData.setConstants(constantsService.findAllWhereNotDeleted());
            mathData.setParameters(parametersService.findAllWhereNotDeleted());
            mathData.setExpressions(expressionsService.findAllWhereNotDeleted());
        } catch(Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok(mathData);
    }
}
