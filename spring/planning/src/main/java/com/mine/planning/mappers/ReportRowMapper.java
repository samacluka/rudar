package com.mine.planning.mappers;

import com.mine.planning.models.entities.Report;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.mine.planning.utils.RowMapperUtil.*;

public class ReportRowMapper implements RowMapper<Report> {
    @Override
    public Report mapRow(ResultSet rs, int rowNum) throws SQLException {
        Report report = new Report();
        report.setId(getLong(rs,"id"));
        report.setName(getString(rs,"name"));
        return report;
    }
}
