package com.mine.planning.services.entities;

import com.mine.planning.models.entities.Answer;
import com.mine.planning.repositories.AnswersRepository;
import com.mine.planning.services.entities.base.BTRServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

@Service
public class AnswersService extends BTRServiceImpl<Answer, AnswersRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(AnswersService.class);

}
