package com.rudar.missioncontrol.services.entities;

import com.rudar.missioncontrol.models.entities.Dimension;
import com.rudar.missioncontrol.repositories.DimensionsRepository;
import com.rudar.missioncontrol.services.entities.base.BaseServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

@Service
public class DimensionsService extends BaseServiceImpl<Dimension, DimensionsRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(DimensionsService.class);

}
