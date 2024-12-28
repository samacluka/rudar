package com.mine.planning.services.entities;

import com.mine.planning.models.entities.Task;
import com.mine.planning.repositories.TasksRepository;
import com.mine.planning.services.entities.base.BTRServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

@Service
public class TasksService extends BTRServiceImpl<Task, TasksRepository> {

    @Autowired
    private JdbcTemplate db;

    private static final Logger LOG = LoggerFactory.getLogger(TasksService.class);

    public Boolean toggleVerified(long id) {
        return db.update("UPDATE tasks SET reviewed = NOT reviewed WHERE id = ?", id) > 0;
    }

}
