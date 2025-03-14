package com.rudar.missioncontrol.repositories;

import com.rudar.missioncontrol.models.entities.Filter;
import com.rudar.missioncontrol.repositories.base.BaseRepository;
import jakarta.transaction.Transactional;
import org.springframework.data.jpa.repository.Modifying;
import org.springframework.data.jpa.repository.Query;
import org.springframework.lang.NonNull;

import java.util.List;

public interface FiltersRepository extends BaseRepository<Filter> {

    List<Filter> findAllByIsDeletedFalseOrderByFavouriteDesc();

    @Transactional
    @Modifying
    @Query("UPDATE Filter f SET f.favourite = NOT f.favourite WHERE f.id IN :ids")
    void toggleFavouriteByIds(@NonNull List<Long> ids);

}
