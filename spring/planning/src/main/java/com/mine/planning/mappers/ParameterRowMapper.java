package com.mine.planning.mappers;

import com.mine.planning.models.entities.Parameter;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.mine.planning.utils.RowMapperUtil.*;

public class ParameterRowMapper implements RowMapper<Parameter> {
    @Override
    public Parameter mapRow(ResultSet rs, int rowNum) throws SQLException {
        Parameter parameter = new Parameter();
        parameter.setId(getLong(rs,"id"));
        parameter.setVariableName(getString(rs,"variable_name"));
        parameter.setDisplayName(getString(rs,"display_name"));
        parameter.setShortDescription(getString(rs,"short_description"));
        parameter.setDataTypeId(getLong(rs,"data_type_id"));
        parameter.setUomId(getLong(rs,"uom_id"));
        parameter.setPromptId(getLong(rs,"prompt_id"));
        parameter.setOrderNumber(getInt(rs,"order_number"));
        return parameter;
    }
}
