package com.rudar.missioncontrol.services.entities;

import com.rudar.missioncontrol.models.entities.UOM;
import com.rudar.missioncontrol.repositories.UOMsRepository;
import com.rudar.missioncontrol.services.entities.base.BaseServiceImpl;
import com.rudar.missioncontrol.utils.StringUtil;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class UOMsService extends BaseServiceImpl<UOM, UOMsRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(UOMsService.class);

    @Override
    public List<UOM> findAll(){
        return this.repository.findAllByIsDeletedFalseOrderByDimensionIdAsc();
    }

    @Override
    public List<UOM> save(List<UOM> uoms) {
        if(uoms == null || uoms.isEmpty()) return uoms;
        for (UOM uom : uoms) {
            if((uom.getFromPint() == null || !uom.getFromPint()) && uom.getPintName() == null){
                String singularName = StringUtil.singularizeString(uom.getName());
                if(singularName != null) singularName = singularName.toLowerCase();
                uom.setPintName(singularName);
            }
        }
        return super.save(uoms);
    }
}
