package com.mine.planning.controllers;

import com.mine.planning.models.grouped.StaticData;
import com.mine.planning.services.entities.CurrenciesService;
import com.mine.planning.services.entities.LocationsService;
import com.mine.planning.services.entities.UOMsService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api")
public class StaticDataController {

    @Autowired
    private CurrenciesService currenciesService;

    @Autowired
    private LocationsService locationsService;

    @Autowired
    private UOMsService uomsService;

    @GetMapping("/staticData")
    public ResponseEntity<StaticData> getStaticData() {
        StaticData staticData = new StaticData();
        try {
            staticData.setCurrencies(currenciesService.getAll());
            staticData.setLocations(locationsService.getAll());
            staticData.setUoms(uomsService.getAll());
        } catch (Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok(staticData);
    }
}
