package com.mine.planning.services.entities;

import com.mine.planning.mappers.ExpressionRowMapper;
import com.mine.planning.models.entities.Expression;
import com.mine.planning.utils.VariableNameUtil;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.namedparam.NamedParameterJdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.*;

@Service
public class ExpressionsService {

    private static final Logger LOG = LoggerFactory.getLogger(ExpressionsService.class);

    @Autowired
    private JdbcTemplate db;

    public List<Expression> getAll(){
        String sql = "SELECT * FROM expressions WHERE deleted_at IS NULL ORDER BY id";

        try {
            return db.query(sql, new ExpressionRowMapper());
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }

    public List<Expression> saveExpressions(List<Expression> expressions) {
        expressions.forEach(e -> e.setVariableName(VariableNameUtil.removeNonAlphaNumeric(e.getVariableName())));
        String insertSql = "INSERT INTO expressions (variable_name, display_name, expressions, uom_id, order_number) VALUES (?, ?, ?, ?)";
        String updateSql = "UPDATE expressions SET variable_name = ?, display_name = ?, expressions = ?, uom_id = ?, order_number = ? WHERE id = ?";
        List<Expression> savedExpressions = new ArrayList<>();
        for (Expression expression : expressions) {
            if (expression.getId() == null) {
                db.update(insertSql, expression.getVariableName(), expression.getDisplayName(), expression.getExpression(), expression.getUomId(), expression.getOrderNumber());
                Long generatedId = db.queryForObject("SELECT LAST_INSERT_ID()", Long.class);
                expression.setId(generatedId);
            } else {
                db.update(updateSql, expression.getVariableName(), expression.getDisplayName(), expression.getExpression(), expression.getUomId(), expression.getOrderNumber());
            }
            savedExpressions.add(expression);
        }
        return savedExpressions;
    }

    public void deleteById(long id, boolean hard) {
        String sql;
        if(hard) {
            sql = "DELETE FROM expressions WHERE id = :id";
        } else {
            sql = "UPDATE expressions SET deleted_at = NOW() WHERE id = :id";
        }

        Map<String, Object> params = new HashMap<>();
        params.put("id", id);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        namedParameterJdbcTemplate.update(sql, params);
    }
}
