package com.mine.planning.mappers;

import com.mine.planning.models.entities.Parameter;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

public class ParameterRowMapper implements RowMapper<Parameter> {
    @Override
    public Parameter mapRow(ResultSet rs, int rowNum) throws SQLException {
        Parameter parameter = new Parameter();
        parameter.setId(rs.getLong("id"));
        parameter.setVariableName(rs.getString("variable_name"));
        parameter.setDisplayName(rs.getString("display_name"));
        parameter.setDataTypeId(rs.getLong("data_type_id"));
        parameter.setUomId(rs.getLong("uom_id"));
        return parameter;
    }
}
