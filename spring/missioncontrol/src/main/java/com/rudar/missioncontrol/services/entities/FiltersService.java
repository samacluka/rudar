package com.rudar.missioncontrol.services.entities;

import com.rudar.missioncontrol.models.entities.Filter;
import com.rudar.missioncontrol.repositories.FiltersRepository;
import com.rudar.missioncontrol.services.entities.base.BaseServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class FiltersService extends BaseServiceImpl<Filter, FiltersRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(FiltersService.class);

    public List<Filter> findAllOrderedAndNotDeleted(){
        return this.repository.findAllByIsDeletedFalseOrderByFavouriteDesc();
    }

    public void toggleFavourites(List<Long> ids) {
        this.repository.toggleFavouriteByIds(ids);
    }
}
