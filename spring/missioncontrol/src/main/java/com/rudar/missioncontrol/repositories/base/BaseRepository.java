package com.rudar.missioncontrol.repositories.base;

import com.rudar.missioncontrol.models.entities.base.BaseModel;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Modifying;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.NoRepositoryBean;
import org.springframework.lang.NonNull;
import org.springframework.transaction.annotation.Transactional;

import java.util.ArrayList;
import java.util.Collection;
import java.util.List;
import java.util.Optional;

@NoRepositoryBean
public interface BaseRepository<T extends BaseModel> extends JpaRepository<T, Long> {

    Optional<List<T>> findByIdIn(Collection<Long> ids);
    List<T> findByIsDeletedFalse();

    // Method to set deleted_at field to NOW() for a single entity
    @Transactional
    @Modifying
    @Query("UPDATE #{#entityName} e SET e.deletedAt = CURRENT_TIMESTAMP WHERE e.id = :id")
    void softDelete(Long id);

    // Method to set deleted_at field to NOW() for multiple entities
    @Transactional
    @Modifying
    @Query("UPDATE #{#entityName} e SET e.deletedAt = CURRENT_TIMESTAMP WHERE e.id IN :ids")
    void softDelete(Collection<Long> ids);

    // Custom method to set deleted_at field to NOW() for a single entity
    @Transactional
    default void softDelete(@NonNull T entity) {
        softDelete(entity.getId());
    }

    // Custom method to set deleted_at field to NOW() for multiple entities
    @Transactional
    default void softDelete(@NonNull Iterable<T> entities) {
        List<Long> ids = new ArrayList<>();
        entities.forEach(entity -> ids.add(entity.getId()));
        softDelete(ids);
    }
}

