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

import java.sql.Types;
import java.util.*;

@Service
public class ReportParametersService {

    private static final Logger LOG = LoggerFactory.getLogger(ReportParametersService.class);

    @Autowired
    private JdbcTemplate db;

    public List<ReportParameter> getByReportIds(List<Long> reportIds){
        if(reportIds == null) return Collections.emptyList();

        String sql = "SELECT * FROM report_parameters WHERE deleted_at IS NULL AND report_id IN (:report_ids) ORDER BY parameter_id";

        Map<String, Object> params = new HashMap<>();
        params.put("report_ids", reportIds);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        return namedParameterJdbcTemplate.query(sql, params, new ReportParameterRowMapper());
    }

    public List<ReportParameter> getReportParameters(long reportId) {
        String sql = """
                SELECT *
                FROM report_parameters
                WHERE
                    report_id = ?
                    AND data_type_id = ?
                    AND number_value IS NOT NULL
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
        String insertSql = "INSERT INTO report_parameters (report_id, parameter_id, data_type_id, uom_id, variable_name, display_name, notes, date_value, string_value, number_value, boolean_value) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)";
        String updateSql = "UPDATE report_parameters SET report_id = ?, parameter_id = ?, data_type_id = ?, uom_id = ?, variable_name = ?, display_name = ?, notes = ?, date_value = ?, string_value = ?, number_value = ?, boolean_value = ? WHERE id = ?";
        List<ReportParameter> savedReportParameters = new ArrayList<>();
        for (ReportParameter reportParameter : reportParameters) {
            if (reportParameter.getId() == null || reportParameter.getId() <= 0) {
                db.update(insertSql, reportParameter.getReportId(), reportParameter.getParameterId(), reportParameter.getDataTypeId(), reportParameter.getUomId(), reportParameter.getVariableName(), reportParameter.getDisplayName(), reportParameter.getNotes(), reportParameter.getDateValue(), reportParameter.getStringValue(), reportParameter.getNumberValue(), reportParameter.getBooleanValue());
                Long generatedId = db.queryForObject("SELECT LAST_INSERT_ID()", Long.class);
                reportParameter.setId(generatedId);
            } else {
                if(
                        reportParameter.getDateValue() != null
                        && reportParameter.getStringValue() != null
                        && reportParameter.getNumberValue() != null
                        && reportParameter.getBooleanValue() != null
                ){
                    reportParameter.setNotes(null);
                }

                db.update(updateSql, reportParameter.getReportId(), reportParameter.getParameterId(), reportParameter.getDataTypeId(), reportParameter.getUomId(), reportParameter.getVariableName(), reportParameter.getDisplayName(), reportParameter.getNotes(), reportParameter.getDateValue(), reportParameter.getStringValue(), reportParameter.getNumberValue(), reportParameter.getBooleanValue(), reportParameter.getId());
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
