package com.rudar.missioncontrol.services.entities;

import com.rudar.missioncontrol.mappers.ExpressionRowMapper;
import com.rudar.missioncontrol.models.entities.Expression;
import com.rudar.missioncontrol.repositories.ExpressionsRepository;
import com.rudar.missioncontrol.services.entities.base.BaseServiceImpl;
import com.rudar.missioncontrol.utils.StringUtil;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.Collection;
import java.util.Collections;
import java.util.List;

@Service
public class ExpressionsService extends BaseServiceImpl<Expression, ExpressionsRepository> {

    @Autowired
    private JdbcTemplate db;

    private static final Logger LOG = LoggerFactory.getLogger(ExpressionsService.class);

    @Override
    public List<Expression> findAllWhereNotDeleted(){
        String sql = """
                SELECT
                    ex.*,
                    NOT EXISTS (SELECT 1 FROM evaluations e WHERE e.expression_id = ex.id) AS updatable
                FROM expressions ex
                WHERE ex.is_deleted = 0
                GROUP BY ex.id
                """;
        try {
            return db.query(sql, new ExpressionRowMapper());
        } catch(DataAccessException e) {
            LOG.error("Failed to get non-deleted expressions", e);
            return Collections.emptyList();
        }
    }

    @Override
    public List<Expression> save(Collection<Expression> expressions) {
        if(expressions == null || expressions.isEmpty()) return (List<Expression>) expressions;
        expressions.forEach(e -> e.setVariableName(StringUtil.alphanumericAndCamelCase(e.getVariableName())));
        return super.save(expressions);
    }

}
