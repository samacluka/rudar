package com.rudar.missioncontrol.controllers;

import com.rudar.missioncontrol.controllers.base.BaseController;
import com.rudar.missioncontrol.models.entities.Filter;
import com.rudar.missioncontrol.services.entities.FiltersService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.function.Supplier;

@RestController
@RequestMapping("/api/filters")
public class FilterController extends BaseController<Filter> {

    FiltersService filtersService;

    FilterController(FiltersService filtersService){
        super(filtersService);
        this.filtersService = filtersService;
    }

    @Override
    protected Supplier<List<Filter>> getFindAllNonDeletedMethod() {
        return filtersService::findAllOrderedAndNotDeleted;
    }

    @PostMapping("/favourite")
    public ResponseEntity<Boolean> toggleFavourite(@RequestBody List<Long> ids) {
        try {
            filtersService.toggleFavourites(ids);
        } catch(Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok(true);
    }
}
