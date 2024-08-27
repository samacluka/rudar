package com.mine.planning.services.entities;

import com.mine.planning.models.entities.DataType;
import com.mine.planning.models.entities.ReportParameter;
import com.mine.planning.repositories.ReportParametersRepository;
import com.mine.planning.services.entities.base.BaseServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.*;

@Service
public class ReportParametersService extends BaseServiceImpl<ReportParameter, ReportParametersRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(ReportParametersService.class);

    @Autowired
    private JdbcTemplate db;

    public List<ReportParameter> getByReportIds(List<Long> reportIds){
        return this.repository.findAllByReportIdInAndDeletedAtIsNullOrderByParameterIdAsc(reportIds);
    }

    public List<ReportParameter> getReportParameters(long reportId) {
        return this.repository.findAllByReportIdAndDataTypeIdAndNumberValueIsNotNull(reportId, DataType.values.NUMBER.getValue());
    }

    public List<ReportParameter> save(List<ReportParameter> reportParameters) {
        if(reportParameters == null || reportParameters.isEmpty()) return reportParameters;
        reportParameters.forEach(reportParameter -> {
            if( reportParameter.getDateValue() != null && reportParameter.getStringValue() != null && reportParameter.getNumberValue() != null && reportParameter.getBooleanValue() != null ){
                reportParameter.setNotes(null);
            }
        });

        return this.saveAll(reportParameters);
    }

    public void deleteByReportId(Long reportId, boolean hard) {
        if(hard){
            this.repository.deleteByReportId(reportId);
        }
        else {
            this.repository.softDeleteByReportId(reportId);
        }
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
