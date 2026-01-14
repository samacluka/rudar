package com.rudar.missioncontrol.mappers;

import com.rudar.missioncontrol.models.entities.ReportParameter;
import org.springframework.jdbc.core.RowMapper;
import org.springframework.lang.NonNull;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.rudar.missioncontrol.utils.RowMapperUtil.*;

public class ReportParameterRowMapper implements RowMapper<ReportParameter> {
    @Override
    public ReportParameter mapRow(@NonNull ResultSet rs, int rowNum) throws SQLException {
        ReportParameter reportParameter = new ReportParameter();
        reportParameter.setId(getLong(rs,"id"));
        reportParameter.setParameterId(getLong(rs,"parameter_id"));
        reportParameter.setPromptId(getLong(rs,"prompt_id"));
        reportParameter.setErrorNotes(getString(rs,"error_notes"));
        reportParameter.setVerified(getBoolean(rs,"verified"));
        reportParameter.setReportId(getLong(rs,"report_id"));
        reportParameter.setDateValue(getLocalDate(rs,"date_value"));
        reportParameter.setStringValue(getString(rs,"string_value"));
        reportParameter.setNumberValue(getDouble(rs,"number_value"));
        reportParameter.setBooleanValue(getBoolean(rs,"boolean_value"));

        return reportParameter;
    }
}
