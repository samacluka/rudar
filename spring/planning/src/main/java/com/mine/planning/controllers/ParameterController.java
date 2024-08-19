package com.mine.planning.controllers;

import com.mine.planning.models.entities.Parameter;
import com.mine.planning.services.entities.ParametersService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.Collections;
import java.util.List;

@RestController
@RequestMapping("/api/parameters")
public class ParameterController {

    @Autowired
    ParametersService parametersService;

    @GetMapping
    public ResponseEntity<List<Parameter>> getAllParameters() {
        List<Parameter> parameters = parametersService.getAll();
        if(parameters != null) {
            return new ResponseEntity<>(parameters, HttpStatus.OK);
        }
        else {
            return new ResponseEntity<>(HttpStatus.INTERNAL_SERVER_ERROR);
        }
    }

    @PostMapping
    public ResponseEntity<List<Parameter>> saveParameters(@RequestBody List<Parameter> parameters) {
        if(parameters.isEmpty()) return new ResponseEntity<>(Collections.emptyList(), HttpStatus.BAD_REQUEST);
        List<Parameter> newParameters = parametersService.save(parameters);
        return new ResponseEntity<>(newParameters, newParameters != null && !newParameters.isEmpty() ? HttpStatus.OK : HttpStatus.INTERNAL_SERVER_ERROR);
    }

    @DeleteMapping
    public ResponseEntity<Void> deleteParameters(@RequestBody List<Long> ids) {
        parametersService.deleteByIds(ids, Boolean.FALSE);
        return new ResponseEntity<>(HttpStatus.OK);
    }

}
