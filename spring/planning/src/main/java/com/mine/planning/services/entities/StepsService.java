package com.mine.planning.services.entities;

import com.mine.planning.models.entities.Step;
import com.mine.planning.repositories.StepsRepository;
import com.mine.planning.services.entities.base.BaseServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

@Service
public class StepsService extends BaseServiceImpl<Step, StepsRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(StepsService.class);

}
