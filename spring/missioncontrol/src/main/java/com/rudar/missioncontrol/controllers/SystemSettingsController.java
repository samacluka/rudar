package com.rudar.missioncontrol.controllers;

import com.rudar.missioncontrol.config.AppProperties;
import com.rudar.missioncontrol.models.misc.Worker;
import com.rudar.missioncontrol.models.responses.SystemSettings;
import com.rudar.missioncontrol.services.communication.RabbitMQQueueService;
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

        systemSettings.setDomain(appProperties.getDomain());

        systemSettings.setMissionControlSubDomain(appProperties.getMcSubDomain());
        systemSettings.setRabbitMQSubDomain(appProperties.getRabbitMqSubDomain());
        systemSettings.setSuperSetSubDomain(appProperties.getSuperSetSubDomain());

        systemSettings.setMissionControlPort(appProperties.getBackendPort());
        systemSettings.setSuperSetPort(appProperties.getSuperSetPort());
        systemSettings.setRabbitMQPort(String.valueOf(appProperties.getRabbitMQPort()));

        return ResponseEntity.ok(systemSettings);
    }

    @GetMapping("/workers")
    public ResponseEntity<List<Worker>> getQueues() {
        List<Worker> workers = rabbitMQQueueService.getAllWorkers();
        return ResponseEntity.ok(workers);
    }
}
