package com.mine.planning.controllers;

import com.mine.planning.models.entities.UOMDimension;
import com.mine.planning.services.entities.UOMDimensionsService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.ArrayList;
import java.util.List;

@RestController
@RequestMapping("/api/uomDimensions")
public class UOMDimensionController {

    @Autowired
    private UOMDimensionsService uomsService;

    @GetMapping
    public ResponseEntity<List<UOMDimension>> getUOMDimensions() {
        List<UOMDimension> uomDimensions;
        try {
            uomDimensions = new ArrayList<>(uomsService.getAll());
        } catch (Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok(uomDimensions);
    }

    @PostMapping
    public ResponseEntity<List<UOMDimension>> setUOMDimensions(@RequestBody List<UOMDimension> uomDimensions) {
        List<UOMDimension> saved;
        try {
            saved = new ArrayList<>(uomsService.save(uomDimensions));
        } catch(Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok(saved);
    }

    @DeleteMapping
    public ResponseEntity<Void> deleteUOMDimensionS(@RequestBody List<Long> uomDimensionIds) {
        try {
            uomsService.deleteByIds(uomDimensionIds, Boolean.FALSE);
        } catch(Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok().build();
    }
}
