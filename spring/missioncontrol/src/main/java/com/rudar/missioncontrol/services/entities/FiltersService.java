package com.rudar.missioncontrol.services.entities;

import com.rudar.missioncontrol.models.entities.Filter;
import com.rudar.missioncontrol.repositories.FiltersRepository;
import com.rudar.missioncontrol.services.entities.base.BaseServiceImpl;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class FiltersService extends BaseServiceImpl<Filter, FiltersRepository> {

    public List<Filter> findAllOrderedAndNotDeleted(){
        return this.repository.findAllByIsDeletedFalseOrderByFavouriteDesc();
    }

    public void toggleFavourites(List<Long> ids) {
        this.repository.toggleFavouriteByIds(ids);
    }
}
