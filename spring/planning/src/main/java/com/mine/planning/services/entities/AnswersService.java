package com.mine.planning.services.entities;

import com.mine.planning.models.entities.Answer;
import com.mine.planning.repositories.AnswersRepository;
import com.mine.planning.services.entities.base.BTRServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

@Service
public class AnswersService extends BTRServiceImpl<Answer, AnswersRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(AnswersService.class);

    @Autowired
    private JdbcTemplate db;

    public Boolean toggleVerified(long id) {
        return db.update("UPDATE answers SET verified = NOT verified WHERE id = ?", id) > 0;
    }

}
