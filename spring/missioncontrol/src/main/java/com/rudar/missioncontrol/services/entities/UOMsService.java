package com.rudar.missioncontrol.services.entities;

import com.rudar.missioncontrol.models.entities.UOM;
import com.rudar.missioncontrol.repositories.UOMsRepository;
import com.rudar.missioncontrol.services.entities.base.BaseServiceImpl;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class UOMsService extends BaseServiceImpl<UOM, UOMsRepository> {

    @Override
    public List<UOM> findAll(){
        return this.repository.findAllByIsDeletedFalseOrderByDimensionIdAsc();
    }

}
