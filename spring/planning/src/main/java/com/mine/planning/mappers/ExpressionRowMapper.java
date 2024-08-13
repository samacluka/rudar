package com.mine.planning.mappers;

import com.mine.planning.models.entities.Expression;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

public class ExpressionRowMapper implements RowMapper<Expression> {
    @Override
    public Expression mapRow(ResultSet rs, int rowNum) throws SQLException {
        Expression expression = new Expression();
        expression.setId(rs.getLong("id"));
        expression.setVariableName(rs.getString("variable_name"));
        expression.setDisplayName(rs.getString("display_name"));
        expression.setExpression(rs.getString("expression"));
        expression.setUomId(rs.getLong("uom_id"));
        expression.setOrderNumber(rs.getInt("order_number"));
        return expression;
    }
}
