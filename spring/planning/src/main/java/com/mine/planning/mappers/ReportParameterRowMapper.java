package com.mine.planning.mappers;

import com.mine.planning.models.entities.ReportParameter;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

public class ReportParameterRowMapper implements RowMapper<ReportParameter> {
    @Override
    public ReportParameter mapRow(ResultSet rs, int rowNum) throws SQLException {
        ReportParameter reportParameter = new ReportParameter();
        reportParameter.setId(rs.getLong("id"));
        reportParameter.setReportId(rs.getLong("report_id"));
        reportParameter.setParameterId(rs.getLong("parameter_id"));
        reportParameter.setDataTypeId(rs.getLong("data_type_id"));
        reportParameter.setUomId(rs.getLong("uom_id"));
        reportParameter.setVariableName(rs.getString("variable_name"));
        reportParameter.setDisplayName(rs.getString("display_name"));
        reportParameter.setDateValue(rs.getDate("date_value"));
        reportParameter.setStringValue(rs.getString("string_value"));
        reportParameter.setNumberValue(rs.getDouble("number_value"));
        reportParameter.setBooleanValue(rs.getBoolean("boolean_value"));

        reportParameter.setVariableName(rs.getString("variable_name"));

        return reportParameter;
    }
}
