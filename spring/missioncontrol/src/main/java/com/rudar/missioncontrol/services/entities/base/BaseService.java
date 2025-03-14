package com.rudar.missioncontrol.services.entities.base;

import com.rudar.missioncontrol.models.entities.base.BaseModel;

import java.util.List;
import java.util.Optional;

public interface BaseService<T extends BaseModel> {

    List<T> findAll();
    List<T> findAllWhereNotDeleted();

    Optional<T> findById(Long id);
    List<T> findByIdIn(List<Long> ids);

    T save(T entity);

    List<T> save(List<T> entities);

    void deleteById(Long id, boolean hard);

    void deleteById(List<Long> ids, boolean hard);

    void delete(T entity, boolean hard);

    void delete(List<T> entities, boolean hard);
}
