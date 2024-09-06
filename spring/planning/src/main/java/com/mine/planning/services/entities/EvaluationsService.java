package com.mine.planning.services.entities;

import com.mine.planning.models.entities.Constant;
import com.mine.planning.models.entities.Evaluation;
import com.mine.planning.models.entities.Expression;
import com.mine.planning.models.entities.ReportParameter;
import com.mine.planning.repositories.EvaluationsRepository;
import com.mine.planning.services.entities.base.BTRServiceImpl;
import com.mine.planning.utils.ExpressionsUtil;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.*;
import java.util.function.Function;
import java.util.stream.Collectors;

@Service
public class EvaluationsService extends BTRServiceImpl<Evaluation, EvaluationsRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(EvaluationsService.class);

    @Autowired
    private ConstantsService constantsService;

    @Autowired
    private ExpressionsService expressionsService;

    @Autowired
    private ReportParametersService reportParametersService;

    public List<Evaluation> evaluateExpressions(long reportId){
        Map<String, Double> variables = new LinkedHashMap<>();

        List<Constant> constants = constantsService.findAll();
        LinkedHashMap<String, Double> constantsMap = constants.stream()
                .collect(Collectors.toMap(
                        Constant::getVariableName,
                        Constant::getValue,
                        (oldValue, newValue) -> newValue,
                        LinkedHashMap::new
                ));
        variables.putAll(constantsMap);

        List<ReportParameter> reportParameters = reportParametersService.getNumberTypesByReportIdWithParameters(reportId);
        LinkedHashMap<String, Double> reportParametersMap = reportParameters.stream()
                .filter(rp -> rp.getParameter() != null)
                .collect(Collectors.toMap(
                        rp -> rp.getParameter().getVariableName(),
                        ReportParameter::getNumberValue,
                        (oldValue, newValue) -> newValue,
                        LinkedHashMap::new
                ));
        variables.putAll(reportParametersMap);

        List<Expression> expressionList = expressionsService.getAll();
        LinkedHashMap<String, Expression> expressions = expressionList.stream()
                .collect(Collectors.toMap(
                        Expression::getVariableName,
                        Function.identity(),
                        (oldValue, newValue) -> newValue,
                        LinkedHashMap::new
                ));

        List<Evaluation> evaluated = ExpressionsUtil.evaluateExpressions(variables, expressions);
        evaluated.forEach(e -> e.setReportId(reportId));
        return super.save(evaluated);
    }

    @Override
    public List<Evaluation> save(List<Evaluation> evaluations) {
        if(evaluations == null || evaluations.isEmpty()) return evaluations;
        evaluations.forEach(evaluation -> {
            if( evaluation.getValue() != null ){
                evaluation.setErrorNotes(null);
            }
        });

        return super.save(evaluations);
    }

    public void deleteByExpressionIds(List<Long> expressionIds, boolean hard) {
        if(hard) {
            this.repository.deleteByExpressionIds(expressionIds);
        } else {
            this.repository.softDeleteByExpressionIds(expressionIds);
        }
    }
}
