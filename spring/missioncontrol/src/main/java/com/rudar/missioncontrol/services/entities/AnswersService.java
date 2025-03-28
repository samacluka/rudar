package com.rudar.missioncontrol.services.entities;

import com.rudar.missioncontrol.mappers.AnswerRowMapper;
import com.rudar.missioncontrol.models.entities.Answer;
import com.rudar.missioncontrol.repositories.AnswersRepository;
import com.rudar.missioncontrol.services.entities.base.BTRServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.Collections;
import java.util.List;

@Service
public class AnswersService extends BTRServiceImpl<Answer, AnswersRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(AnswersService.class);

    @Autowired
    private JdbcTemplate db;

    public List<Answer> getByPromptGroupAndReportId(Long promptGroupId, Long reportId){
        String whereCondition;

        if(promptGroupId == null) whereCondition = "";
        else if(promptGroupId < 1) whereCondition = "AND p.prompt_group_id IS NULL";
        else whereCondition = "AND p.prompt_group_id = ?";

        String sql = String.format("""
                SELECT a.*
                FROM answers a
                LEFT JOIN prompts p ON p.id = a.prompt_id
                WHERE a.is_deleted = 0 AND a.report_id = ? %s
                """, whereCondition);

        try {
            if(whereCondition.contains("?")) return db.query(sql, new AnswerRowMapper(), reportId, promptGroupId);
            else return db.query(sql, new AnswerRowMapper(), reportId);
        } catch(DataAccessException e) {
            LOG.error("Failed to get answers by report id: " + reportId, e);
            return Collections.emptyList();
        }
    }

    public Boolean toggleVerified(long id) {
        try {
            return db.update("UPDATE answers SET verified = NOT verified WHERE id = ?", id) > 0;
        } catch(DataAccessException e){
            LOG.error("Failed to toggle answers.verified", e);
            return Boolean.FALSE;
        }
    }

}
