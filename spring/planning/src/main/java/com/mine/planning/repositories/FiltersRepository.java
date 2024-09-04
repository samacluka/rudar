package com.mine.planning.repositories;

import com.mine.planning.models.entities.Filter;
import com.mine.planning.repositories.base.BaseRepository;

import jakarta.transaction.Transactional;
import org.springframework.data.jpa.repository.Modifying;
import org.springframework.data.jpa.repository.Query;
import org.springframework.lang.NonNull;

import java.util.List;

public interface FiltersRepository extends BaseRepository<Filter> {

    List<Filter> findAllByDeletedAtIsNullOrderByFavouriteDesc();

    @Transactional
    @Modifying
    @Query("UPDATE Filter f SET f.favourite = NOT f.favourite WHERE f.id IN :ids")
    void toggleFavouriteByIds(@NonNull List<Long> ids);

}
