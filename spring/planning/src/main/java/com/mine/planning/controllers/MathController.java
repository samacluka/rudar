package com.mine.planning.controllers;

import com.mine.planning.models.requests.DeleteMathRequest;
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
            mathData.setConstants(constantsService.save(mathData.getConstants()));
            mathData.setParameters(parametersService.save(mathData.getParameters()));
            mathData.setExpressions(expressionsService.save(mathData.getExpressions()));
        } catch(Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok(mathData);
    }

    @DeleteMapping
    public ResponseEntity<Void> setMath(@RequestBody DeleteMathRequest deleteMathRequest) {
        try {
            constantsService.deleteByIds(deleteMathRequest.getConstantIds(), Boolean.FALSE);
            parametersService.deleteByIds(deleteMathRequest.getParameterIds(), Boolean.FALSE);
            expressionsService.deleteByIds(deleteMathRequest.getExpressionIds(), Boolean.FALSE);
        } catch(Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok().build();
    }
}
