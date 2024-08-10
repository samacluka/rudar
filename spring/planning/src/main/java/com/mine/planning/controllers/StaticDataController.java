package com.mine.planning.controllers;

import com.mine.planning.models.grouped.StaticData;
import com.mine.planning.services.entities.StaticDataService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api")
public class StaticDataController {

    @Autowired
    private StaticDataService staticDataService;

    @GetMapping("/staticData")
    public ResponseEntity<StaticData> getStaticData() {
        StaticData staticData = staticDataService.getStaticData();
        return ResponseEntity.ok(staticData);
    }
}
