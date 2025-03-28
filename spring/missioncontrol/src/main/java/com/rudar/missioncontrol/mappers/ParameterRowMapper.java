package com.rudar.missioncontrol.mappers;

import com.rudar.missioncontrol.models.entities.Parameter;
import org.springframework.jdbc.core.RowMapper;
import org.springframework.lang.NonNull;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.rudar.missioncontrol.utils.RowMapperUtil.*;

public class ParameterRowMapper implements RowMapper<Parameter> {
    @Override
    public Parameter mapRow(@NonNull ResultSet rs, int rowNum) throws SQLException {
        Parameter expression = new Parameter();
        expression.setId(getLong(rs,"id"));
        expression.setVariableName(getString(rs, "variable_name"));
        expression.setDisplayName(getString(rs, "display_name"));
        expression.setShortDescription(getString(rs, "short_description"));
        expression.setDataTypeId(getLong(rs, "data_type_id"));
        expression.setPromptId(getLong(rs, "prompt_id"));
        expression.setUomId(getLong(rs, "uom_id"));
        expression.setDimensionId(getLong(rs, "dimension_id"));
        expression.setOrderNumber(getInt(rs, "order_number"));
        expression.setUpdatable(getBoolean(rs, "updatable"));
        return expression;
    }
}
