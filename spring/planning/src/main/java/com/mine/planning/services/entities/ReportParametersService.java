package com.mine.planning.services.entities;

import com.mine.planning.models.entities.DataType;
import com.mine.planning.models.entities.ReportParameter;
import com.mine.planning.repositories.ReportParametersRepository;
import com.mine.planning.services.entities.base.BTRServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

import java.util.*;

@Service
public class ReportParametersService extends BTRServiceImpl<ReportParameter, ReportParametersRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(ReportParametersService.class);

    public List<ReportParameter> getNumberTypesByReportId(long reportId) {
        return this.repository.findAllByReportIdAndDataTypeIdAndNumberValueIsNotNull(reportId, DataType.NUMBER);
    }

    public List<ReportParameter> save(List<ReportParameter> reportParameters) {
        if(reportParameters == null || reportParameters.isEmpty()) return reportParameters;
        reportParameters.forEach(reportParameter -> {
            if( reportParameter.getDateValue() != null && reportParameter.getStringValue() != null && reportParameter.getNumberValue() != null && reportParameter.getBooleanValue() != null ){
                reportParameter.setNotes(null);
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
