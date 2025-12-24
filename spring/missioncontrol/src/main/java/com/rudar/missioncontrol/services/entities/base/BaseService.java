package com.rudar.missioncontrol.services.entities.base;

import com.rudar.missioncontrol.models.entities.base.BaseModel;

import java.util.Collection;
import java.util.List;
import java.util.Optional;

public interface BaseService<T extends BaseModel> {

    List<T> findAll();
    List<T> findAllWhereNotDeleted();

    Optional<T> findById(Long id);
    List<T> findByIdIn(Collection<Long> ids);

    T save(T entity);

    List<T> save(Collection<T> entities);

    void deleteById(Long id, boolean hard);

    void deleteById(Collection<Long> ids, boolean hard);

    void delete(T entity, boolean hard);

    void delete(Collection<T> entities, boolean hard);
}
