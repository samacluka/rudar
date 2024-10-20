package com.mine.planning.controllers;

import com.mine.planning.config.AppProperties;
import com.mine.planning.models.responses.SystemSettings;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/system")
public class SystemSettingsController {

    @Autowired
    private AppProperties appProperties;

    @GetMapping
    public ResponseEntity<SystemSettings> getSystemSettings() {
        SystemSettings systemSettings = new SystemSettings();
        systemSettings.setIsDiskEnabled(appProperties.getFileStorageLocation() != null && !appProperties.getFileStorageLocation().isBlank());
        systemSettings.setAllowedSteps(appProperties.getAllowedSteps());
        return ResponseEntity.ok(systemSettings);
    }
}
