package com.mine.planning.services.entities;

import com.mine.planning.mappers.AnswerRowMapper;
import com.mine.planning.models.entities.Answer;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.namedparam.NamedParameterJdbcTemplate;
import org.springframework.stereotype.Service;

import java.sql.Types;
import java.util.*;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

@Service
public class AnswersService {

    private static final Logger LOG = LoggerFactory.getLogger(AnswersService.class);

    @Autowired
    private JdbcTemplate db;

    public static String extractJson(String answer) {
        String jsonPattern = "\\{(?:[^{}]|\\{[^{}]*\\})*\\}";
        Pattern pattern = Pattern.compile(jsonPattern);
        Matcher matcher = pattern.matcher(answer);

        if (matcher.find()) {
            return matcher.group();
        } else {
            return null;
        }
    }

    public List<Answer> getByReportId(Long reportId){
        String sql = "SELECT a.id, a.prompt_id, a.prompt_text, a.answer, p.order_number FROM answers a LEFT JOIN prompts p ON a.prompt_id = p.id WHERE report_id = ?";

        try {
            return db.query(sql, new Object[]{reportId}, new int[]{Types.BIGINT}, new AnswerRowMapper());
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }

    public void deleteById(Long id, boolean hard){
        deleteByIds(Collections.singletonList(id), hard);
    }

    public void deleteByIds(List<Long> ids, boolean hard) {
        if(ids == null) return;
        ids = ids.stream().filter(Objects::nonNull).toList();
        if(ids.isEmpty()) return;

        String sql;
        if(hard) {
            sql = "DELETE FROM answers WHERE id IN (:ids)";
        } else {
            sql = "UPDATE answers SET deleted_at = NOW() WHERE id IN (:ids)";
        }

        Map<String, Object> params = new HashMap<>();
        params.put("ids", ids);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        namedParameterJdbcTemplate.update(sql, params);
    }

    public void deleteByReportId(Long report_id, boolean hard) {
        if(report_id == null) return;

        String sql;
        if(hard) {
            sql = "DELETE FROM answers WHERE report_id = :report_id";
        } else {
            sql = "UPDATE answers SET deleted_at = NOW() WHERE report_id = :report_id";
        }

        Map<String, Object> params = new HashMap<>();
        params.put("report_id", report_id);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        namedParameterJdbcTemplate.update(sql, params);
    }
}
