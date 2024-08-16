package com.mine.planning.mappers;

import com.mine.planning.models.entities.ReportParameter;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.mine.planning.utils.RowMapperUtil.*;

public class ReportParameterRowMapper implements RowMapper<ReportParameter> {
    @Override
    public ReportParameter mapRow(ResultSet rs, int rowNum) throws SQLException {
        ReportParameter reportParameter = new ReportParameter();
        reportParameter.setId(getLong(rs, "id"));
        reportParameter.setReportId(getLong(rs, "report_id"));
        reportParameter.setParameterId(getLong(rs, "parameter_id"));
        reportParameter.setDataTypeId(getLong(rs, "data_type_id"));
        reportParameter.setUomId(getLong(rs, "uom_id"));
        reportParameter.setVariableName(getString(rs, "variable_name"));
        reportParameter.setDisplayName(getString(rs, "display_name"));
        reportParameter.setDateValue(getDate(rs, "date_value"));
        reportParameter.setStringValue(getString(rs, "string_value"));
        reportParameter.setNumberValue(getDouble(rs, "number_value"));
        reportParameter.setBooleanValue(getBoolean(rs, "boolean_value"));

        reportParameter.setVariableName(getString(rs, "variable_name"));

        return reportParameter;
    }
}
