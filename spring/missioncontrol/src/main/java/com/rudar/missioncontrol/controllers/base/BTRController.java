package com.rudar.missioncontrol.controllers.base;

import com.rudar.missioncontrol.models.entities.base.BTRModel;
import com.rudar.missioncontrol.services.entities.base.BTRService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

public abstract class BTRController<T extends BTRModel> extends BaseController<T> {

    private final BTRService<T> btrService;

    protected BTRController(BTRService<T> btrService) {
        super(btrService);
        this.btrService = btrService;
    }

    @GetMapping(params = {"deleted", "reportId", "reportIds"})
    public ResponseEntity<List<T>> getByReportId(
            @RequestParam(required = false) Boolean deleted,
            @RequestParam(required = false) Long reportId,
            @RequestParam(required = false) List<Long> reportIds) {
        if(reportId == null && reportIds == null) return ResponseEntity.badRequest().build();
        List<T> entity;

        if(deleted == null || !deleted){
            if(reportId != null){
                entity = btrService.getNonDeletedByReportId(reportId);
            } else {
                entity = btrService.getNonDeletedByReportIds(reportIds);
            }
        } else {
            if(reportId != null){
                entity = btrService.getByReportId(reportId);
            } else {
                entity = btrService.getByReportIds(reportIds);
            }
        }

        return entity != null ? ResponseEntity.ok(entity) : ResponseEntity.notFound().build();
    }

    @DeleteMapping(params = {"reportId"})
    public ResponseEntity<Void> deleteByReportId(@RequestParam Long reportId) {
        if(reportId == null) return ResponseEntity.badRequest().build();
        btrService.deleteByReportId(reportId, Boolean.FALSE);
        return ResponseEntity.noContent().build();
    }
}

