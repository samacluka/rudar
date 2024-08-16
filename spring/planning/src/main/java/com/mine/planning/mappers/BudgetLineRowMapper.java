package com.mine.planning.mappers;

import com.mine.planning.models.entities.BudgetLine;
import org.springframework.jdbc.core.RowMapper;
import java.sql.ResultSet;
import java.sql.SQLException;

import static com.mine.planning.utils.RowMapperUtil.*;

public class BudgetLineRowMapper implements RowMapper<BudgetLine> {
    @Override
    public BudgetLine mapRow(ResultSet rs, int rowNum) throws SQLException {
        BudgetLine budgetLine = new BudgetLine();
        budgetLine.setId(getLong(rs,"id"));
        budgetLine.setBudgetId(getLong(rs,"budget_id"));
        budgetLine.setParentId(getLong(rs,"parent_id"));
        budgetLine.setTitle(getString(rs,"title"));
        budgetLine.setRate(getDouble(rs,"rate"));
        budgetLine.setQuantity(getDouble(rs,"quantity"));
        budgetLine.setLineTotal(getDouble(rs,"line_total"));
        budgetLine.setNotes(getString(rs,"notes"));
        budgetLine.setLineNum(getInt(rs,"line_num"));
        return budgetLine;
    }
}
