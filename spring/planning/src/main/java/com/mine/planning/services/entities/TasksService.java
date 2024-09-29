package com.mine.planning.services.entities;

import com.mine.planning.models.entities.Task;
import com.mine.planning.repositories.TasksRepository;
import com.mine.planning.services.entities.base.BTRServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

@Service
public class TasksService extends BTRServiceImpl<Task, TasksRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(TasksService.class);

}
