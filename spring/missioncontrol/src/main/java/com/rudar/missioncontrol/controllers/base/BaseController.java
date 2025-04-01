package com.rudar.missioncontrol.controllers.base;

import com.rudar.missioncontrol.models.entities.base.BaseModel;
import com.rudar.missioncontrol.services.entities.base.BaseService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

public abstract class BaseController<T extends BaseModel> {

    private final BaseService<T> baseService;

    protected BaseController(BaseService<T> baseService) {
        this.baseService = baseService;
    }

    @GetMapping("/{id}")
    public ResponseEntity<T> getById(@PathVariable Long id) {
        if(id == null) return ResponseEntity.badRequest().build();
        T entity = baseService.findById(id).orElse(null);
        return entity != null ? ResponseEntity.ok(entity) : ResponseEntity.notFound().build();
    }

    @GetMapping("/includeDeleted")
    public ResponseEntity<List<T>> getAll() {
        List<T> entities = baseService.findAll();
        return ResponseEntity.ok(entities);
    }

    @GetMapping
    public ResponseEntity<List<T>> getAllWhereNotDeleted() {
        List<T> entities = baseService.findAllWhereNotDeleted();
        return ResponseEntity.ok(entities);
    }

    @PostMapping
    public ResponseEntity<List<T>> saveAll(@RequestBody List<T> entities) {
        if(entities == null || entities.isEmpty()) return ResponseEntity.badRequest().build();
        List<T> savedEntities = baseService.save(entities);
        return ResponseEntity.ok(savedEntities);
    }

    @PostMapping("/create")
    public ResponseEntity<T> create(@RequestBody T entity) {
        if(entity == null) return ResponseEntity.badRequest().build();
        T createdEntity = baseService.save(entity);
        return ResponseEntity.ok(createdEntity);
    }

    @PutMapping
    public ResponseEntity<T> update(@RequestBody T entity) {
        if(entity == null) return ResponseEntity.badRequest().build();
        T updatedEntity = baseService.save(entity);
        return updatedEntity != null ? ResponseEntity.ok(updatedEntity) : ResponseEntity.notFound().build();
    }

    @DeleteMapping("/{id}")
    public ResponseEntity<Void> delete(@PathVariable Long id) {
        if(id == null) return ResponseEntity.badRequest().build();
        baseService.deleteById(id, Boolean.FALSE);
        return ResponseEntity.noContent().build();
    }

    @DeleteMapping
    public ResponseEntity<Void> delete(@RequestBody List<Long> ids) {
        if(ids == null || ids.isEmpty()) return ResponseEntity.badRequest().build();
        baseService.deleteById(ids, Boolean.FALSE);
        return ResponseEntity.noContent().build();
    }
}

