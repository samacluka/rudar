package com.mine.planning.services.entities;

import com.mine.planning.mappers.EvaluationRowMapper;
import com.mine.planning.models.entities.Constant;
import com.mine.planning.models.entities.Evaluation;
import com.mine.planning.models.entities.Expression;
import com.mine.planning.models.entities.ReportParameter;
import com.mine.planning.utils.ExpressionsUtil;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.namedparam.NamedParameterJdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.*;
import java.util.function.Function;
import java.util.stream.Collectors;

@Service
public class EvaluationsService {

    private static final Logger LOG = LoggerFactory.getLogger(EvaluationsService.class);

    @Autowired
    private JdbcTemplate db;

    @Autowired
    private ConstantsService constantsService;

    @Autowired
    private ExpressionsService expressionsService;

    @Autowired
    private ReportParametersService reportParametersService;

    public List<Evaluation> evaluateExpressions(long reportId){
        Map<String, Double> variables = new LinkedHashMap<>();

        List<Constant> constants = constantsService.getAll();
        LinkedHashMap<String, Double> constantsMap = constants.stream()
                .collect(Collectors.toMap(
                        Constant::getVariableName,
                        Constant::getValue,
                        (oldValue, newValue) -> newValue,
                        LinkedHashMap::new
                ));
        variables.putAll(constantsMap);

        List<ReportParameter> reportParameters = reportParametersService.getReportParameters(reportId);
        LinkedHashMap<String, Double> reportParametersMap = reportParameters.stream()
                .collect(Collectors.toMap(
                        ReportParameter::getVariableName,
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
        save(evaluated);
        return evaluated;
    }

    public List<Evaluation> getByReportIds(List<Long> reportIds){
        if(reportIds == null) return Collections.emptyList();
        reportIds = reportIds.stream().filter(Objects::nonNull).toList();
        if(reportIds.isEmpty()) return Collections.emptyList();

        String sql = "SELECT * FROM evaluations WHERE deleted_at IS NULL AND report_id IN (:report_ids) ORDER BY order_number";

        Map<String, Object> params = new HashMap<>();
        params.put("report_ids", reportIds);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        return namedParameterJdbcTemplate.query(sql, params, new EvaluationRowMapper());
    }

    public List<Evaluation> save(List<Evaluation> evaluations) {
        if(evaluations == null || evaluations.isEmpty()) return evaluations;
        String insertSql = "INSERT INTO evaluations (report_id, expression_id, variable_name, display_name, expression, value, uom_id, notes, order_number) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)";
        String updateSql = "UPDATE evaluations SET report_id = ?, expression_id = ?, variable_name = ?, display_name = ?, expression = ?, value = ?, uom_id = ?, notes = ?, order_number = ? WHERE id = ?";
        List<Evaluation> savedEvaluations = new ArrayList<>();
        for (Evaluation evaluation : evaluations) {
            if (evaluation.getId() == null || evaluation.getId() <= 0) {
                db.update(insertSql, evaluation.getReportId(), evaluation.getExpressionId(), evaluation.getVariableName(), evaluation.getDisplayName(), evaluation.getExpressionString(), evaluation.getValue(), evaluation.getUomId(), evaluation.getNotes(), evaluation.getOrderNumber());
                Long generatedId = db.queryForObject("SELECT LAST_INSERT_ID()", Long.class);
                evaluation.setId(generatedId);
            } else {
                db.update(updateSql, evaluation.getReportId(), evaluation.getExpressionId(), evaluation.getVariableName(), evaluation.getDisplayName(), evaluation.getExpressionString(), evaluation.getValue(), evaluation.getUomId(), evaluation.getNotes(), evaluation.getOrderNumber(), evaluation.getId());
            }
            savedEvaluations.add(evaluation);
        }
        return savedEvaluations;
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
            sql = "DELETE FROM evaluations WHERE id IN (:ids)";
        } else {
            sql = "UPDATE evaluations SET deleted_at = NOW() WHERE id IN (:ids)";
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
            sql = "DELETE FROM evaluations WHERE report_id = :report_id";
        } else {
            sql = "UPDATE evaluations SET deleted_at = NOW() WHERE report_id = :report_id";
        }

        Map<String, Object> params = new HashMap<>();
        params.put("report_id", report_id);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        namedParameterJdbcTemplate.update(sql, params);
    }
}
