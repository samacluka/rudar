package com.mine.planning.controllers;

import com.mine.planning.models.entities.Dimension;
import com.mine.planning.services.entities.DimensionsService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.ArrayList;
import java.util.List;

@RestController
@RequestMapping("/api/dimensions")
public class DimensionController {

    @Autowired
    private DimensionsService uomsService;

    @GetMapping
    public ResponseEntity<List<Dimension>> getDimensions() {
        List<Dimension> dimensions;
        try {
            dimensions = new ArrayList<>(uomsService.getAll());
        } catch (Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok(dimensions);
    }

    @PostMapping
    public ResponseEntity<List<Dimension>> setDimensions(@RequestBody List<Dimension> dimensions) {
        List<Dimension> saved;
        try {
            saved = new ArrayList<>(uomsService.save(dimensions));
        } catch(Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok(saved);
    }

    @DeleteMapping
    public ResponseEntity<Void> deleteDimensions(@RequestBody List<Long> dimensionIds) {
        try {
            uomsService.deleteByIds(dimensionIds, Boolean.FALSE);
        } catch(Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok().build();
    }
}
