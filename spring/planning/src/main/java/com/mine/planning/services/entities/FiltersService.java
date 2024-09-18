package com.mine.planning.services.entities;

import com.mine.planning.models.entities.Filter;
import com.mine.planning.repositories.FiltersRepository;
import com.mine.planning.services.entities.base.BaseServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

import java.util.Collections;
import java.util.List;

@Service
public class FiltersService extends BaseServiceImpl<Filter, FiltersRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(FiltersService.class);

    public void toggleFavourite(Long id){
        toggleFavourites(Collections.singletonList(id));
    }

    public List<Filter> findAllOrderedAndNotDeleted(){
        return this.repository.findAllByDeletedAtIsNullOrderByFavouriteDesc();
    }

    public void toggleFavourites(List<Long> ids) {
        this.repository.toggleFavouriteByIds(ids);
    }
}
