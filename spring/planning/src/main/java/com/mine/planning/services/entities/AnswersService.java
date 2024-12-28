package com.mine.planning.services.entities;

import com.mine.planning.mappers.AnswerRowMapper;
import com.mine.planning.mappers.PromptRowMapper;
import com.mine.planning.models.entities.Answer;
import com.mine.planning.repositories.AnswersRepository;
import com.mine.planning.services.entities.base.BTRServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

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
                WHERE a.deleted_at IS NULL AND a.report_id = ? %s
                """, whereCondition);

        if(whereCondition.contains("?")) return db.query(sql, new AnswerRowMapper(), reportId, promptGroupId);
        else return db.query(sql, new AnswerRowMapper(), reportId);
    }

    public Boolean toggleVerified(long id) {
        return db.update("UPDATE answers SET verified = NOT verified WHERE id = ?", id) > 0;
    }

}
