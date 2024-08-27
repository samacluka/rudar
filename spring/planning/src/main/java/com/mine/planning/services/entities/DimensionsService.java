package com.mine.planning.services.entities;

import com.mine.planning.models.entities.Dimension;
import com.mine.planning.repositories.DimensionsRepository;
import com.mine.planning.services.entities.base.BaseServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

import java.util.*;

@Service
public class DimensionsService extends BaseServiceImpl<Dimension, DimensionsRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(DimensionsService.class);

}
