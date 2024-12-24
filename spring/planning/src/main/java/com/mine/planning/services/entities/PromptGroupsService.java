package com.mine.planning.services.entities;

import com.mine.planning.models.entities.PromptGroup;
import com.mine.planning.repositories.PromptGroupsRepository;
import com.mine.planning.services.entities.base.BaseServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

@Service
public class PromptGroupsService extends BaseServiceImpl<PromptGroup, PromptGroupsRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(PromptGroupsService.class);

}
