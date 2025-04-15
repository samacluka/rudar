package com.rudar.missioncontrol.controllers;

import com.rudar.missioncontrol.controllers.base.BaseController;
import com.rudar.missioncontrol.models.entities.Parameter;
import com.rudar.missioncontrol.models.entities.Prompt;
import com.rudar.missioncontrol.services.entities.ParametersService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.function.Supplier;

@RestController
@RequestMapping("/api/parameters")
public class ParameterController extends BaseController<Parameter> {

    ParametersService parametersService;

    ParameterController(ParametersService parametersService){
        super(parametersService);
        this.parametersService = parametersService;
    }

    @GetMapping(params = {"deleted", "promptGroupId"})
    public ResponseEntity<List<Parameter>> getByPromptGroup(@RequestParam(required = false) Boolean deleted,
                                                            @RequestParam(required = false) Long promptGroupId) {
        List<Parameter> entities;
        if(deleted == null || !deleted){
            entities = parametersService.findAllWhereNotDeleted(promptGroupId);
        }
        else {
            entities = parametersService.findAll();
        }
        return ResponseEntity.ok(entities);
    }

    @Override
    protected Supplier<List<Parameter>> getFindAllNonDeletedMethod(){
        return () -> parametersService.findAllWhereNotDeleted(null);
    }

}
