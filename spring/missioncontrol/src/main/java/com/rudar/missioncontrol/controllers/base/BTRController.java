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

    @GetMapping("/byReportId/{id}")
    public ResponseEntity<List<T>> getByReportId(@PathVariable Long id) {
        if(id == null) return ResponseEntity.badRequest().build();
        List<T> entity = btrService.getByReportId(id);
        return entity != null ? ResponseEntity.ok(entity) : ResponseEntity.notFound().build();
    }

    @GetMapping("/getNonDeletedByReportId/{id}")
    public ResponseEntity<List<T>> getNonDeletedByReportId(@PathVariable Long id) {
        if(id == null) return ResponseEntity.badRequest().build();
        List<T> entity = btrService.getNonDeletedByReportId(id);
        return entity != null ? ResponseEntity.ok(entity) : ResponseEntity.notFound().build();
    }

    @GetMapping("/getByReportIds")
    public ResponseEntity<List<T>> getByReportIds(@RequestParam List<Long> ids) {
        if(ids == null) return ResponseEntity.badRequest().build();
        List<T> entity = btrService.getByReportIds(ids);
        return entity != null ? ResponseEntity.ok(entity) : ResponseEntity.notFound().build();
    }

    @GetMapping("/getNonDeletedByReportIds")
    public ResponseEntity<List<T>> getNonDeletedByReportIds(@RequestParam List<Long> ids) {
        if(ids == null) return ResponseEntity.badRequest().build();
        List<T> entity = btrService.getNonDeletedByReportIds(ids);
        return entity != null ? ResponseEntity.ok(entity) : ResponseEntity.notFound().build();
    }

    @DeleteMapping("/byReportId")
    public ResponseEntity<Void> deleteByReportId(@RequestBody Long id) {
        if(id == null) return ResponseEntity.badRequest().build();
        btrService.deleteByReportId(id, Boolean.FALSE);
        return ResponseEntity.noContent().build();
    }
}

