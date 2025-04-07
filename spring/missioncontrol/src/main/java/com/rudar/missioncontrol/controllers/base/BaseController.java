package com.rudar.missioncontrol.controllers.base;

import com.rudar.missioncontrol.models.entities.base.BaseModel;
import com.rudar.missioncontrol.services.entities.base.BaseService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.function.Supplier;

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

    @GetMapping(params = "deleted")
    public ResponseEntity<List<T>> getList(@RequestParam(required = false) Boolean deleted) {
        List<T> entities;
        if(deleted == null || !deleted){
            Supplier<List<T>> findAllNonDeletedMethod = getFindAllNonDeletedMethod();
            entities = findAllNonDeletedMethod.get();
        }
        else {
            entities = baseService.findAll();
        }
        return ResponseEntity.ok(entities);
    }

    @PostMapping
    public ResponseEntity<List<T>> saveList(@RequestBody List<T> entities) {
        if(entities == null || entities.isEmpty()) return ResponseEntity.badRequest().build();
        List<T> savedEntities = baseService.save(entities);
        return ResponseEntity.ok(savedEntities);
    }

    @PutMapping
    public ResponseEntity<T> save(@RequestBody T entity) {
        if(entity == null) return ResponseEntity.badRequest().build();
        T updatedEntity = baseService.save(entity);
        return updatedEntity != null ? ResponseEntity.ok(updatedEntity) : ResponseEntity.notFound().build();
    }

    @DeleteMapping
    public ResponseEntity<Boolean> deleteList(@RequestBody List<Long> ids) {
        if(ids == null || ids.isEmpty()) return ResponseEntity.badRequest().build();
        try {
            baseService.deleteById(ids, Boolean.FALSE);
            return ResponseEntity.ok(true);
        } catch(Exception e){
            return ResponseEntity.internalServerError().build();
        }
    }

    protected Supplier<List<T>> getFindAllNonDeletedMethod(){
        return baseService::findAllWhereNotDeleted;
    }
}

