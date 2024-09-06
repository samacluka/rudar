package com.mine.planning.services.entities;

import com.mine.planning.models.entities.DataType;
import com.mine.planning.repositories.DataTypesRepository;
import com.mine.planning.services.entities.base.BaseServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;


@Service
public class DataTypesService extends BaseServiceImpl<DataType, DataTypesRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(DataTypesService.class);

}
