package com.rudar.missioncontrol.controllers;

import com.rudar.missioncontrol.services.scheduled.ReplicateData;
import com.rudar.missioncontrol.services.scheduled.ReportReconciliationService;
import com.rudar.missioncontrol.services.search.LuceneIndexService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.annotation.Secured;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/admin")
public class AdminController {

    @Autowired
    ReplicateData replicateData;

    @Autowired
    LuceneIndexService luceneIndexService;

    @Autowired
    ReportReconciliationService reportReconciliationService;

    @Secured("ADMIN")
    @GetMapping("/crons/{task}")
    public ResponseEntity<Void> runCrons(@PathVariable String task) {
        try {
            if ("copy".equals(task)) replicateData.copyDatabase();
            else if ("lucene".equals(task)) luceneIndexService.optimizeIndex();
            else if ("fsrecon".equals(task)) reportReconciliationService.reconcileReports();
            return ResponseEntity.ok().build();
        } catch (Exception e) {
            return ResponseEntity.internalServerError().build();
        }
    }

}
