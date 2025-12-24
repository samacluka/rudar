package com.rudar.missioncontrol.services.entities;

import com.rudar.missioncontrol.models.entities.Evaluation;
import com.rudar.missioncontrol.repositories.EvaluationsRepository;
import com.rudar.missioncontrol.services.entities.base.BTRServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.Collection;
import java.util.List;

@Service
public class EvaluationsService extends BTRServiceImpl<Evaluation, EvaluationsRepository> {

    @Autowired
    private JdbcTemplate db;

    private static final Logger LOG = LoggerFactory.getLogger(EvaluationsService.class);

    @Override
    public List<Evaluation> save(Collection<Evaluation> evaluations) {
        if(evaluations == null || evaluations.isEmpty()) return (List<Evaluation>) evaluations;
        evaluations.forEach(evaluation -> {
            if( evaluation.getValue() != null ){
                evaluation.setErrorNotes(null);
            }
        });

        return super.save(evaluations);
    }

    public Boolean toggleVerified(long id) {
        try {
            return db.update("UPDATE evaluations SET verified = NOT verified WHERE id = ?", id) > 0;
        } catch(DataAccessException e) {
            LOG.error("Failed to toggle evaluation.verified", e);
            return Boolean.FALSE;
        }
    }

}
