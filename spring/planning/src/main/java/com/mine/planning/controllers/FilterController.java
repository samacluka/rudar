package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BaseController;
import com.mine.planning.models.entities.Filter;
import com.mine.planning.services.entities.FiltersService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/filters")
public class FilterController extends BaseController<Filter> {

    FiltersService filtersService;

    FilterController(FiltersService filtersService){
        super(filtersService);
        this.filtersService = filtersService;
    }

    @Override
    @GetMapping
    public ResponseEntity<List<Filter>> getAllWhereNotDeleted() {
        List<Filter> entities = filtersService.findAllOrderedAndNotDeleted();
        return ResponseEntity.ok(entities);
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
}
