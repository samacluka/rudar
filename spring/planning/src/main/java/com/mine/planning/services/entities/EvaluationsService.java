package com.mine.planning.services.entities;

import com.mine.planning.models.entities.Evaluation;
import com.mine.planning.repositories.EvaluationsRepository;
import com.mine.planning.services.entities.base.BTRServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class EvaluationsService extends BTRServiceImpl<Evaluation, EvaluationsRepository> {

    @Autowired
    private JdbcTemplate db;

    private static final Logger LOG = LoggerFactory.getLogger(EvaluationsService.class);

    @Override
    public List<Evaluation> save(List<Evaluation> evaluations) {
        if(evaluations == null || evaluations.isEmpty()) return evaluations;
        evaluations.forEach(evaluation -> {
            if( evaluation.getValue() != null ){
                evaluation.setErrorNotes(null);
            }
        });

        return super.save(evaluations);
    }

    public Boolean toggleVerified(long id) {
        return db.update("UPDATE evaluations SET verified = NOT verified WHERE id = ?", id) > 0;
    }

}
