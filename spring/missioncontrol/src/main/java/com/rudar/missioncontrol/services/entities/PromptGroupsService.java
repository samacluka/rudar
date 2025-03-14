package com.rudar.missioncontrol.services.entities;

import com.rudar.missioncontrol.models.entities.PromptGroup;
import com.rudar.missioncontrol.repositories.PromptGroupsRepository;
import com.rudar.missioncontrol.services.entities.base.BaseServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

@Service
public class PromptGroupsService extends BaseServiceImpl<PromptGroup, PromptGroupsRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(PromptGroupsService.class);

}
