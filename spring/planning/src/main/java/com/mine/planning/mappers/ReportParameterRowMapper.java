package com.mine.planning.mappers;

import com.mine.planning.models.entities.Parameter;
import com.mine.planning.models.entities.ReportParameter;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.mine.planning.utils.RowMapperUtil.*;

public class ReportParameterRowMapper implements RowMapper<ReportParameter> {
    @Override
    public ReportParameter mapRow(ResultSet rs, int rowNum) throws SQLException {
        ReportParameter reportParameter = new ReportParameter();
        reportParameter.setId(getLong(rs,"id"));
        reportParameter.setReportId(getLong(rs, "report_id"));
        reportParameter.setParameterId(getLong(rs, "parameter_id"));
        reportParameter.setErrorNotes(getString(rs, "error_notes"));
        reportParameter.setDateValue(getDate(rs, "date_value"));
        reportParameter.setStringValue(getString(rs, "string_value"));
        reportParameter.setNumberValue(getDouble(rs, "number_value"));
        reportParameter.setBooleanValue(getBoolean(rs, "boolean_value"));

        try {
            Parameter parameter = new Parameter();
            parameter.setId(getLong(rs, "parameter_id"));
            parameter.setVariableName(getString(rs, "parameter_variable_name"));
            parameter.setDisplayName(getString(rs, "parameter_display_name"));
            parameter.setShortDescription(getString(rs, "parameter_short_description"));
            parameter.setDataTypeId(getLong(rs, "parameter_data_type_id"));
            parameter.setUomId(getLong(rs, "parameter_uom_id"));
            parameter.setPromptId(getLong(rs, "parameter_prompt_id"));
            parameter.setOrderNumber(getInt(rs, "parameter_order_number"));

            reportParameter.setParameter(parameter);
        } catch (Exception e){
            reportParameter.setParameter(null);
        }

        return reportParameter;
    }
}
