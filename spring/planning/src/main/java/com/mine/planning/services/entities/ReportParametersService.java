package com.mine.planning.services.entities;

import com.mine.planning.models.entities.DataType;
import com.mine.planning.models.entities.Parameter;
import com.mine.planning.models.entities.ReportParameter;
import com.mine.planning.repositories.ReportParametersRepository;
import com.mine.planning.services.entities.base.BTRServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.*;
import java.util.function.Function;
import java.util.stream.Collectors;

@Service
public class ReportParametersService extends BTRServiceImpl<ReportParameter, ReportParametersRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(ReportParametersService.class);

    @Autowired
    ParametersService parametersService;

    public List<ReportParameter> getNumberTypesByReportIdWithParameters(long reportId) {
        List<ReportParameter> reportParameters = this.repository.findAllByReportIdAndDataTypeIdAndNumberValueIsNotNull(reportId, DataType.NUMBER);
        List<Long> parameterIds = reportParameters.stream().map(ReportParameter::getParameterId).toList();
        List<Parameter> parameters = parametersService.findByIdIn(parameterIds);
        Map<Long, Parameter> parameterMap = parameters.stream().collect(Collectors.toMap(Parameter::getId, Function.identity()));
        reportParameters.forEach(rp -> rp.setParameter(parameterMap.get(rp.getParameterId())));
        return reportParameters;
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
