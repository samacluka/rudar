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
        String sql = "SELECT * FROM expressions WHERE deleted_at IS NULL ORDER BY order_number";

        try {
            return db.query(sql, new ExpressionRowMapper());
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }

    public List<Expression> save(List<Expression> expressions) {
        if(expressions == null || expressions.isEmpty()) return expressions;
        expressions.forEach(e -> e.setVariableName(VariableNameUtil.removeNonAlphaNumeric(e.getVariableName())));
        String insertSql = "INSERT INTO expressions (variable_name, display_name, short_description, expression, uom_id, order_number) VALUES (?, ?, ?, ?, ?, ?)";
        String updateSql = "UPDATE expressions SET variable_name = ?, display_name = ?, short_description = ?, expression = ?, uom_id = ?, order_number = ? WHERE id = ?";
        List<Expression> savedExpressions = new ArrayList<>();
        for (Expression expression : expressions) {
            if (expression.getId() == null || expression.getId() <= 0) {
                db.update(insertSql, expression.getVariableName(), expression.getDisplayName(), expression.getShortDescription(),  expression.getExpression(), expression.getUomId(), expression.getOrderNumber());
                Long generatedId = db.queryForObject("SELECT LAST_INSERT_ID()", Long.class);
                expression.setId(generatedId);
            } else {
                db.update(updateSql, expression.getVariableName(), expression.getDisplayName(), expression.getShortDescription(), expression.getExpression(), expression.getUomId(), expression.getOrderNumber(), expression.getId());
            }
            savedExpressions.add(expression);
        }
        return savedExpressions;
    }

    public void deleteById(Long id, boolean hard){
        deleteByIds(Collections.singletonList(id), hard);
    }

    public void deleteByIds(List<Long> ids, boolean hard) {
        if(ids == null) return;
        ids = ids.stream().filter(Objects::nonNull).toList();
        if(ids.isEmpty()) return;

        String sql;
        String evaluationSQL;
        if(hard) {
            sql = "DELETE FROM expressions WHERE id IN (:ids)";
            evaluationSQL = "DELETE FROM evaluations WHERE expression_id IN (:ids)";
        } else {
            sql = "UPDATE expressions SET deleted_at = NOW() WHERE id IN (:ids)";
            evaluationSQL = "UPDATE evaluations SET deleted_at = NOW() WHERE expression_id IN (:ids)";
        }

        Map<String, Object> params = new HashMap<>();
        params.put("ids", ids);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        namedParameterJdbcTemplate.update(sql, params);
        namedParameterJdbcTemplate.update(evaluationSQL, params);
    }
}
