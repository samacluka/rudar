package com.mine.planning.mappers;

import com.mine.planning.models.entities.Evaluation;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.mine.planning.utils.RowMapperUtil.*;

public class EvaluationRowMapper implements RowMapper<Evaluation> {
    @Override
    public Evaluation mapRow(ResultSet rs, int rowNum) throws SQLException {
        Evaluation evaluation = new Evaluation();
        evaluation.setId(getLong(rs,"id"));
        evaluation.setReportId(getLong(rs,"report_id"));
        evaluation.setExpressionId(getLong(rs,"expression_id"));
        evaluation.setVariableName(getString(rs,"variable_name"));
        evaluation.setDisplayName(getString(rs,"display_name"));
        evaluation.setExpressionString(getString(rs,"expression"));
        evaluation.setValue(getDouble(rs,"value"));
        evaluation.setUomId(getLong(rs,"uom_id"));
        evaluation.setNotes(getString(rs,"notes"));
        evaluation.setOrderNumber(getInt(rs,"order_number"));
        return evaluation;
    }
}
