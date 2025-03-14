package com.rudar.missioncontrol.controllers;

import com.rudar.missioncontrol.controllers.base.BaseController;
import com.rudar.missioncontrol.models.entities.Parameter;
import com.rudar.missioncontrol.services.entities.ParametersService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;

@RestController
@RequestMapping("/api/parameters")
public class ParameterController extends BaseController<Parameter> {

    ParametersService parametersService;

    ParameterController(ParametersService parametersService){
        super(parametersService);
        this.parametersService = parametersService;
    }

    @GetMapping("/byPromptGroup/{promptGroupId}")
    public ResponseEntity<List<Parameter>> getByPromptGroup(@PathVariable Long promptGroupId) {
        List<Parameter> entities = parametersService.findAllWhereNotDeleted(promptGroupId);
        return ResponseEntity.ok(entities);
    }

}
