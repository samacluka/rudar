package com.mine.planning.controllers;

import com.mine.planning.models.entities.UOM;
import com.mine.planning.services.entities.UOMsService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.ArrayList;
import java.util.List;

@RestController
@RequestMapping("/api/uoms")
public class UOMController {

    @Autowired
    private UOMsService uomsService;

    @GetMapping
    public ResponseEntity<List<UOM>> getUOMs() {
        List<UOM> uoms;
        try {
            uoms = new ArrayList<>(uomsService.getAll());
        } catch (Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok(uoms);
    }

    @PostMapping
    public ResponseEntity<List<UOM>> setUOMs(@RequestBody List<UOM> uoms) {
        List<UOM> saved;
        try {
            saved = new ArrayList<>(uomsService.save(uoms));
        } catch(Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok(saved);
    }

    @DeleteMapping
    public ResponseEntity<Void> deleteUOMS(@RequestBody List<Long> uomIds) {
        try {
            uomsService.deleteByIds(uomIds, Boolean.FALSE);
        } catch(Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok().build();
    }
}
