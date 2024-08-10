package com.mine.planning.controllers;

import com.mine.planning.models.requests.MathDeleteRequest;
import com.mine.planning.models.grouped.MathData;
import com.mine.planning.services.entities.ConstantsService;
import com.mine.planning.services.entities.ExpressionsService;
import com.mine.planning.services.entities.ParametersService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/math")
public class MathController {

    @Autowired
    private ConstantsService constantsService;

    @Autowired
    private ParametersService parametersService;

    @Autowired
    private ExpressionsService expressionsService;

    @GetMapping
    public ResponseEntity<MathData> getMath() {
        MathData mathData = new MathData();
        try {
            mathData.setConstants(constantsService.getAll());
            mathData.setParameters(parametersService.getAll());
            mathData.setExpressions(expressionsService.getAll());
        } catch(Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok(mathData);
    }

    @PostMapping
    public ResponseEntity<MathData> setMath(@RequestBody MathData mathData) {
        try {
            mathData.setConstants(constantsService.saveConstants(mathData.getConstants()));
            mathData.setParameters(parametersService.saveParameters(mathData.getParameters()));
            mathData.setExpressions(expressionsService.saveExpressions(mathData.getExpressions()));
        } catch(Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok(mathData);
    }

    @DeleteMapping
    public ResponseEntity<Void> setMath(@RequestBody MathDeleteRequest mathDeleteRequest) {
        try {
            constantsService.deleteById(mathDeleteRequest.getConstantIds(), Boolean.FALSE);
            parametersService.deleteById(mathDeleteRequest.getParameterIds(), Boolean.FALSE);
            expressionsService.deleteById(mathDeleteRequest.getExpressionIds(), Boolean.FALSE);
        } catch(Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok().build();
    }
}
