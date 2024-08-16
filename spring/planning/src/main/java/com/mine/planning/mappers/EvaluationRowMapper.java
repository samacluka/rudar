package com.mine.planning.mappers;

import com.mine.planning.models.entities.Evaluation;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

public class EvaluationRowMapper implements RowMapper<Evaluation> {
    @Override
    public Evaluation mapRow(ResultSet rs, int rowNum) throws SQLException {
        Evaluation evaluation = new Evaluation();
        evaluation.setId(rs.getLong("id"));
        evaluation.setReportId(rs.getLong("report_id"));
        evaluation.setExpressionId(rs.getLong("expression_id"));
        evaluation.setVariableName(rs.getString("variable_name"));
        evaluation.setDisplayName(rs.getString("display_name"));
        evaluation.setExpression(rs.getString("expression"));
        evaluation.setValue(rs.getDouble("value"));
        evaluation.setUomId(rs.getLong("uom_id"));
        evaluation.setNotes(rs.getString("notes"));
        evaluation.setOrderNumber(rs.getInt("order_number"));
        return evaluation;
    }
}
