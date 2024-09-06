package com.mine.planning.repositories;

import com.mine.planning.models.entities.UOM;
import com.mine.planning.repositories.base.BaseRepository;

import java.util.List;

public interface UOMsRepository extends BaseRepository<UOM> {
    List<UOM> findAllByDeletedAtIsNullOrderByDimensionIdAsc();
}
