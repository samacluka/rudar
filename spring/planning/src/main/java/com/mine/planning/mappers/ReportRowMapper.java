package com.mine.planning.mappers;

import com.mine.planning.models.entities.Report;
import com.mine.planning.models.entities.ReportStatus;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.mine.planning.utils.RowMapperUtil.*;

public class ReportRowMapper implements RowMapper<Report> {
    @Override
    public Report mapRow(ResultSet rs, int rowNum) throws SQLException {
        Report report = new Report();
        report.setId(getLong(rs,"id"));
        report.setPath(getString(rs,"path"));
        report.setName(getString(rs,"name"));
        report.setReportStatusId(getLong(rs,"report_status_id"));
        report.setNotes(getString(rs,"notes"));
        report.setIsIgnored(getBoolean(rs,"is_ignored"));
        report.setProcessingCost(getDouble(rs,"processing_cost"));
        report.setProcessingMilliseconds(getInt(rs,"processing_milliseconds"));

        try {
            ReportStatus reportStatus = new ReportStatus();
            reportStatus.setId(getLong(rs, "report_status_id"));
            reportStatus.setName(getString(rs, "report_status_name"));
            reportStatus.setDescription(getString(rs, "report_status_description"));

            report.setReportStatus(reportStatus);
        } catch (Exception e){
            report.setReportStatus(null);
        }

        return report;
    }
}
