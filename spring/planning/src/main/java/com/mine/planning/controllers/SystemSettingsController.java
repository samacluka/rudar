package com.mine.planning.controllers;

import com.mine.planning.config.AppProperties;
import com.mine.planning.models.misc.Worker;
import com.mine.planning.models.responses.SystemSettings;
import com.mine.planning.services.communication.RabbitMQQueueService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;

@RestController
@RequestMapping("/api/system")
public class SystemSettingsController {

    @Autowired
    private AppProperties appProperties;

    @Autowired
    private RabbitMQQueueService rabbitMQQueueService;

    @GetMapping
    public ResponseEntity<SystemSettings> getSystemSettings() {
        SystemSettings systemSettings = new SystemSettings();
        systemSettings.setIsDiskEnabled(appProperties.getFileStorageLocation() != null && !appProperties.getFileStorageLocation().isBlank());
        return ResponseEntity.ok(systemSettings);
    }

    @GetMapping("/workers")
    public ResponseEntity<List<Worker>> getQueues() {
        List<Worker> workers = rabbitMQQueueService.getAllWorkers();
        return ResponseEntity.ok(workers);
    }
}
