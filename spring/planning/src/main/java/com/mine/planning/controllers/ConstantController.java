package com.mine.planning.controllers;

import com.mine.planning.models.entities.Constant;
import com.mine.planning.services.entities.ConstantsService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.Collections;
import java.util.List;

@RestController
@RequestMapping("/api/constants")
public class ConstantController {

    @Autowired
    ConstantsService constantsService;

    @GetMapping
    public ResponseEntity<List<Constant>> getAllConstants() {
        List<Constant> constants = constantsService.getAll();
        if(constants != null) {
            return new ResponseEntity<>(constants, HttpStatus.OK);
        }
        else {
            return new ResponseEntity<>(HttpStatus.INTERNAL_SERVER_ERROR);
        }
    }

    @PostMapping
    public ResponseEntity<List<Constant>> saveConstants(@RequestBody List<Constant> constants) {
        if(constants.isEmpty()) return new ResponseEntity<>(Collections.emptyList(), HttpStatus.BAD_REQUEST);
        List<Constant> newConstants = constantsService.save(constants);
        return new ResponseEntity<>(newConstants, newConstants != null && !newConstants.isEmpty() ? HttpStatus.OK : HttpStatus.INTERNAL_SERVER_ERROR);
    }

    @DeleteMapping
    public ResponseEntity<Void> deleteConstants(@RequestBody List<Long> ids) {
        constantsService.deleteByIds(ids, Boolean.FALSE);
        return new ResponseEntity<>(HttpStatus.OK);
    }

}
