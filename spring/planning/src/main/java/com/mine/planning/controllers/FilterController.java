package com.mine.planning.controllers;

import com.mine.planning.models.entities.Filter;
import com.mine.planning.models.grouped.MathData;
import com.mine.planning.models.requests.DeleteMathRequest;
import com.mine.planning.services.entities.*;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/filters")
public class FilterController {

    @Autowired
    private FiltersService filtersService;

    @GetMapping
    public ResponseEntity<List<Filter>> getAll() {
        List<Filter> filters = filtersService.getAll();
        return ResponseEntity.ok(filters);
    }

    @PostMapping
    public ResponseEntity<List<Filter>> setFilters(@RequestBody List<Filter> filters) {
        try {
            filters = filtersService.save(filters);
        } catch(Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok(filters);
    }

    @PostMapping("/favourite")
    public ResponseEntity<Void> toggleFavourite(@RequestBody List<Long> ids) {
        try {
            filtersService.toggleFavourites(ids);
        } catch(Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok().build();
    }

    @DeleteMapping
    public ResponseEntity<Void> setMathData(@RequestBody List<Long> ids) {
        try {
            filtersService.deleteByIds(ids, Boolean.FALSE);
        } catch(Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok().build();
    }
}
