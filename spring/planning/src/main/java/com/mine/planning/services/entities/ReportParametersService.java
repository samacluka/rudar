package com.mine.planning.services.entities;

import com.mine.planning.mappers.ReportParameterRowMapper;
import com.mine.planning.models.entities.DataType;
import com.mine.planning.models.entities.ReportParameter;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.namedparam.NamedParameterJdbcTemplate;
import org.springframework.stereotype.Service;

import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Types;
import java.util.*;

@Service
public class ReportParametersService {

    private static final Logger LOG = LoggerFactory.getLogger(ReportParametersService.class);

    @Autowired
    private JdbcTemplate db;

    public List<ReportParameter> getAll(){
        String sql = "SELECT * FROM report_parameters WHERE deleted_at IS NULL ORDER BY order_number";

        try {
            return db.query(sql, new ReportParameterRowMapper());
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }

    public List<ReportParameter> getReportParameters(long reportId) {
        String sql = """
                SELECT rp.*, p.variable_name
                FROM report_parameters rp
                LEFT JOIN parameters p ON p.id = rp.parameter_id
                WHERE
                    rp.report_id = ?
                    AND rp.data_type_id = ?
                    AND rp.number_value IS NOT NULL
            """;

        try {
            return db.query(sql, new Object[]{reportId, DataType.values.NUMBER.getValue()}, new int[]{Types.BIGINT, Types.BIGINT}, new ReportParameterRowMapper());
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }

    public List<ReportParameter> save(List<ReportParameter> reportParameters) {
        if(reportParameters == null || reportParameters.isEmpty()) return reportParameters;
        String insertSql = "INSERT INTO report_parameters (report_id, parameter_id, data_type_id, date_value, string_value, number_value, boolean_value) VALUES (?, ?, ?, ?, ?, ?, ?)";
        String updateSql = "UPDATE report_parameters SET report_id = ?, parameter_id = ?, data_type_id = ?, date_value = ?, string_value = ?, number_value = ?, boolean_value = ? WHERE id = ?";
        List<ReportParameter> savedReportParameters = new ArrayList<>();
        for (ReportParameter reportParameter : reportParameters) {
            if (reportParameter.getId() == null) {
                db.update(insertSql, reportParameter.getReportId(), reportParameter.getParameterId(), reportParameter.getDataTypeId(), reportParameter.getDateValue(), reportParameter.getStringValue(), reportParameter.getNumberValue(), reportParameter.getBooleanValue());
                Long generatedId = db.queryForObject("SELECT LAST_INSERT_ID()", Long.class);
                reportParameter.setId(generatedId);
            } else {
                db.update(updateSql, reportParameter.getReportId(), reportParameter.getParameterId(), reportParameter.getDataTypeId(), reportParameter.getDateValue(), reportParameter.getStringValue(), reportParameter.getNumberValue(), reportParameter.getBooleanValue(), reportParameter.getId());
            }
            savedReportParameters.add(reportParameter);
        }
        return savedReportParameters;
    }

    public void deleteById(Long id, boolean hard){
        deleteByIds(Collections.singletonList(id), hard);
    }

    public void deleteByIds(List<Long> ids, boolean hard) {
        if(ids == null) return;
        ids = ids.stream().filter(Objects::nonNull).toList();
        if(ids.isEmpty()) return;

        String sql;
        if(hard) {
            sql = "DELETE FROM report_parameters WHERE id IN (:ids)";
        } else {
            sql = "UPDATE report_parameters SET deleted_at = NOW() WHERE id IN (:ids)";
        }

        Map<String, Object> params = new HashMap<>();
        params.put("ids", ids);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        namedParameterJdbcTemplate.update(sql, params);
    }

    public void deleteByReportId(Long report_id, boolean hard) {
        if(report_id == null) return;

        String sql;
        if(hard) {
            sql = "DELETE FROM report_parameters WHERE report_id = :report_id";
        } else {
            sql = "UPDATE report_parameters SET deleted_at = NOW() WHERE report_id = :report_id";
        }

        Map<String, Object> params = new HashMap<>();
        params.put("report_id", report_id);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        namedParameterJdbcTemplate.update(sql, params);
    }
}
