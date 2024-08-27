package com.mine.planning.services.entities;

import com.mine.planning.models.entities.UOM;
import com.mine.planning.repositories.UOMsRepository;
import com.mine.planning.services.entities.base.BaseServiceImpl;
import com.mine.planning.utils.StringUtil;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

import java.util.*;

@Service
public class UOMsService extends BaseServiceImpl<UOM, UOMsRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(UOMsService.class);

    @Override
    public List<UOM> findAll(){
        return this.repository.findAllByDeletedAtIsNullOrderByDimensionIdAsc();
    }

    @Override
    public List<UOM> saveAll(List<UOM> uoms) {
        if(uoms == null || uoms.isEmpty()) return uoms;
        for (UOM uom : uoms) {
            if((uom.getFromPint() == null || !uom.getFromPint()) && uom.getPintName() == null){
                String singularName = StringUtil.singularizeString(uom.getName());
                if(singularName != null) singularName = singularName.toLowerCase();
                uom.setPintName(singularName);
            }
        }
        return this.repository.saveAll(uoms);
    }
}
