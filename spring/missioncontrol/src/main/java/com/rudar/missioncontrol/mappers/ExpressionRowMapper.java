package com.rudar.missioncontrol.mappers;

import com.rudar.missioncontrol.models.entities.Expression;
import org.springframework.jdbc.core.RowMapper;
import org.springframework.lang.NonNull;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.rudar.missioncontrol.utils.RowMapperUtil.*;

public class ExpressionRowMapper implements RowMapper<Expression> {
    @Override
    public Expression mapRow(@NonNull ResultSet rs, int rowNum) throws SQLException {
        Expression expression = new Expression();
        expression.setId(getLong(rs,"id"));
        expression.setVariableName(getString(rs, "variable_name"));
        expression.setDisplayName(getString(rs, "display_name"));
        expression.setShortDescription(getString(rs, "short_description"));
        expression.setExpression(getString(rs, "expression"));
        expression.setDataTypeId(getLong(rs, "data_type_id"));
        expression.setUomId(getLong(rs, "uom_id"));
        expression.setOrderNumber(getInt(rs, "order_number"));
        expression.setUpdatable(getBoolean(rs, "updatable"));
        return expression;
    }
}
