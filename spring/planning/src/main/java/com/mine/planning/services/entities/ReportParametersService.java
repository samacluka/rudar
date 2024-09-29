package com.mine.planning.services.entities;

import com.mine.planning.models.entities.ReportParameter;
import com.mine.planning.repositories.ReportParametersRepository;
import com.mine.planning.services.entities.base.BTRServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class ReportParametersService extends BTRServiceImpl<ReportParameter, ReportParametersRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(ReportParametersService.class);

    @Autowired
    private JdbcTemplate db;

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
        return db.update("UPDATE report_parameters SET verified = NOT verified WHERE id = ?", id) > 0;
    }

}
