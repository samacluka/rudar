package com.mine.planning.services.entities;

import com.mine.planning.mappers.ExpressionRowMapper;
import com.mine.planning.models.entities.Expression;
import com.mine.planning.repositories.ExpressionsRepository;
import com.mine.planning.services.entities.base.BaseServiceImpl;
import com.mine.planning.utils.StringUtil;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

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
                    COUNT(ev.id)=0 AS updatable
                FROM expressions ex
                LEFT JOIN evaluations ev ON ev.expression_id = ex.id AND ex.deleted_at IS NULL
                WHERE ex.deleted_at IS NULL
                GROUP BY ex.id
                """;
        return db.query(sql, new ExpressionRowMapper());
    }

    @Override
    public List<Expression> save(List<Expression> expressions) {
        if(expressions == null || expressions.isEmpty()) return expressions;
        expressions.forEach(e -> e.setVariableName(StringUtil.removeAndCamelCase(e.getVariableName())));
        return super.save(expressions);
    }

}
