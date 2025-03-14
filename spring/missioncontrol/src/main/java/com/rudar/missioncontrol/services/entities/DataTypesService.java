package com.rudar.missioncontrol.services.entities;

import com.rudar.missioncontrol.models.entities.DataType;
import com.rudar.missioncontrol.repositories.DataTypesRepository;
import com.rudar.missioncontrol.services.entities.base.BaseServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;


@Service
public class DataTypesService extends BaseServiceImpl<DataType, DataTypesRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(DataTypesService.class);

}
