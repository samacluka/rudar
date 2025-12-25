package com.rudar.missioncontrol.services.entities.base;

import com.rudar.missioncontrol.models.entities.base.BaseModel;
import com.rudar.missioncontrol.repositories.base.BaseRepository;
import org.springframework.beans.factory.annotation.Autowired;

import java.util.Collection;
import java.util.Collections;
import java.util.List;
import java.util.Optional;

public abstract class BaseServiceImpl<T extends BaseModel, R extends BaseRepository<T>> implements BaseService<T> {

    @Autowired
    protected R repository;

    @Override
    public List<T> findAll() {
        return repository.findAll();
    }

    @Override
    public List<T> findAllWhereNotDeleted(){
        return repository.findByIsDeletedFalse();
    }

    @Override
    public Optional<T> findById(Long id) {
        return repository.findById(id);
    }

    @Override
    public List<T> findByIdIn(Collection<Long> ids) {
        return repository.findByIdIn(ids).orElse(Collections.emptyList());
    }

    @Override
    public T save(T entity) {
        return repository.saveAndFlush(entity);
    }

    @Override
    public List<T> save(Collection<T> entities) {
        return repository.saveAllAndFlush(entities);
    }

    @Override
    public void deleteById(Long id, boolean hard) {
        if(hard) {
            repository.deleteById(id);
        } else {
            repository.softDelete(id);
        }
    }

    public void deleteById(Collection<Long> ids, boolean hard) {
        if(hard) {
            repository.deleteAllByIdInBatch(ids);
        } else {
            repository.softDelete(ids);
        }
    }

    @Override
    public void delete(T entity, boolean hard) {
        if (hard) {
            repository.delete(entity);
        } else {
            repository.softDelete(entity);
        }


    }

    @Override
    public void delete(Collection<T> entities, boolean hard) {
        if (hard) {
            repository.deleteAllInBatch(entities);
        } else {
            repository.softDelete(entities);
        }
    }
}

