package com.mine.planning.services.entities;

import com.mine.planning.mappers.ReportParameterRowMapper;
import com.mine.planning.models.entities.ReportParameter;
import com.mine.planning.repositories.ReportParametersRepository;
import com.mine.planning.services.entities.base.BTRServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.*;

@Service
public class ReportParametersService extends BTRServiceImpl<ReportParameter, ReportParametersRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(ReportParametersService.class);

    @Autowired
    private JdbcTemplate db;

    @Autowired
    ParametersService parametersService;

    public List<ReportParameter> getNumberTypesByReportIdWithParameters(long reportId) {
        try {
            String sql = """
                    SELECT
                        rp.*,
                        p.variable_name AS parameter_variable_name,
                        p.display_name AS parameter_display_name,
                        p.short_description AS parameter_short_description,
                        p.data_type_id AS parameter_data_type_id,
                        p.uom_id AS parameter_uom_id,
                        p.prompt_id AS parameter_prompt_id,
                        p.order_number AS parameter_order_number
                    FROM report_parameters rp
                    LEFT JOIN parameters p ON rp.parameter_id = p.id
                    WHERE rp.deleted_at IS NULL AND rp.report_id = ?
                    """;

            return db.query(sql, new ReportParameterRowMapper(), reportId);
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }

    public List<ReportParameter> save(List<ReportParameter> reportParameters) {
        if(reportParameters == null || reportParameters.isEmpty()) return reportParameters;
        reportParameters.forEach(reportParameter -> {
            if( reportParameter.getDateValue() != null || reportParameter.getStringValue() != null || reportParameter.getNumberValue() != null || reportParameter.getBooleanValue() != null ){
                reportParameter.setErrorNotes(null);
            }
        });

        return super.save(reportParameters);
    }

    public void deleteByParameterIds(List<Long> parameterIds, boolean hard) {
        if(hard){
            this.repository.deleteByParameterIds(parameterIds);
        }
        else {
            this.repository.softDeleteByParameterIds(parameterIds);
        }
    }
}
