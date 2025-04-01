package com.rudar.missioncontrol.repositories;

import com.rudar.missioncontrol.models.entities.UOM;
import com.rudar.missioncontrol.repositories.base.BaseRepository;

import java.util.List;

public interface UOMsRepository extends BaseRepository<UOM> {
    List<UOM> findAllByIsDeletedFalseOrderByDimensionIdAsc();
}
