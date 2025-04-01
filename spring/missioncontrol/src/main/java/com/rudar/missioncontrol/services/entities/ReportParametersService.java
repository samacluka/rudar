package com.rudar.missioncontrol.services.entities;

import com.rudar.missioncontrol.mappers.ReportParameterRowMapper;
import com.rudar.missioncontrol.models.entities.ReportParameter;
import com.rudar.missioncontrol.repositories.ReportParametersRepository;
import com.rudar.missioncontrol.services.entities.base.BTRServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.Collections;
import java.util.List;

@Service
public class ReportParametersService extends BTRServiceImpl<ReportParameter, ReportParametersRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(ReportParametersService.class);

    @Autowired
    private JdbcTemplate db;

    public List<ReportParameter> getByPromptGroupAndReportId(Long promptGroupId, Long reportId){
        String whereCondition;

        if(promptGroupId == null) whereCondition = "";
        else if(promptGroupId < 1) whereCondition = "AND p.prompt_group_id IS NULL";
        else whereCondition = "AND p.prompt_group_id = ?";

        String sql = String.format("""
                SELECT rp.*
                FROM report_parameters rp
                LEFT JOIN prompts p ON p.id = rp.prompt_id
                WHERE rp.is_deleted = 0 AND rp.report_id = ? %s
                """, whereCondition);

        try {
            if(whereCondition.contains("?")) return db.query(sql, new ReportParameterRowMapper(), reportId, promptGroupId);
            else return db.query(sql, new ReportParameterRowMapper(), reportId);
        } catch(DataAccessException e){
            LOG.error("Failed to find report parameters", e);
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

    public Boolean toggleVerified(long id) {
        try {
            return db.update("UPDATE report_parameters SET verified = NOT verified WHERE id = ?", id) > 0;
        } catch(DataAccessException e){
            LOG.error("Failed to toggle reportParamer.verified", e);
            return Boolean.FALSE;
        }
    }

}
