package com.rudar.missioncontrol.mappers;

import com.rudar.missioncontrol.models.entities.Report;
import org.springframework.jdbc.core.RowMapper;
import org.springframework.lang.NonNull;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.rudar.missioncontrol.utils.RowMapperUtil.*;

public class ReportRowMapper implements RowMapper<Report> {
    @Override
    public Report mapRow(@NonNull ResultSet rs, int rowNum) throws SQLException {
        Report report = new Report();
        report.setId(getLong(rs,"id"));
        report.setDeletedAt(getLocalDateTime(rs,"deleted_at"));
        report.setPath(getString(rs,"path"));
        report.setName(getString(rs,"name"));
        report.setNotes(getString(rs,"notes"));
        report.setHasBlocks(getBoolean(rs,"has_blocks"));
        report.setHasEmbeddings(getBoolean(rs,"has_embeddings"));

        return report;
    }
}
