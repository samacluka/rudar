package com.mine.planning.controllers;

import com.mine.planning.models.grouped.StaticData;
import com.mine.planning.models.requests.DeleteStaticDataRequest;
import com.mine.planning.services.entities.CurrenciesService;
import com.mine.planning.services.entities.LocationsService;
import com.mine.planning.services.entities.UOMsService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/staticData")
public class StaticDataController {

    @Autowired
    private CurrenciesService currenciesService;

    @Autowired
    private LocationsService locationsService;

    @Autowired
    private UOMsService uomsService;

    @GetMapping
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

    @PostMapping
    public ResponseEntity<StaticData> setStaticData(@RequestBody StaticData staticData) {
        try {
            staticData.setCurrencies(currenciesService.save(staticData.getCurrencies()));
            staticData.setLocations(locationsService.save(staticData.getLocations()));
            staticData.setUoms(uomsService.save(staticData.getUoms()));
        } catch(Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok(staticData);
    }

    @DeleteMapping
    public ResponseEntity<Void> setMath(@RequestBody DeleteStaticDataRequest deleteStaticDataRequest) {
        try {
            currenciesService.deleteByIds(deleteStaticDataRequest.getCurrencyIds(), Boolean.FALSE);
            locationsService.deleteByIds(deleteStaticDataRequest.getLocationIds(), Boolean.FALSE);
            uomsService.deleteByIds(deleteStaticDataRequest.getUomIds(), Boolean.FALSE);
        } catch(Exception e){
            return ResponseEntity.internalServerError().build();
        }
        return ResponseEntity.ok().build();
    }
}
