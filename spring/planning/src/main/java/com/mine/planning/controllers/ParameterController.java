package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BaseController;
import com.mine.planning.models.entities.Parameter;
import com.mine.planning.models.entities.Prompt;
import com.mine.planning.services.entities.ParametersService;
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
