package com.mine.planning.mappers;

import com.mine.planning.models.entities.BudgetLine;
import org.springframework.jdbc.core.RowMapper;
import java.sql.ResultSet;
import java.sql.SQLException;

public class BudgetLineRowMapper implements RowMapper<BudgetLine> {
    @Override
    public BudgetLine mapRow(ResultSet rs, int rowNum) throws SQLException {
        BudgetLine budgetLine = new BudgetLine();
        budgetLine.setId(rs.getLong("id"));
        budgetLine.setBudgetId(rs.getLong("budget_id"));
        budgetLine.setParentId(rs.getLong("parent_id"));
        budgetLine.setTitle(rs.getString("title"));
        budgetLine.setRate(rs.getDouble("rate"));
        budgetLine.setQuantity(rs.getDouble("quantity"));
        budgetLine.setLineTotal(rs.getDouble("line_total"));
        budgetLine.setNotes(rs.getString("notes"));
        budgetLine.setLineNum(rs.getInt("line_num"));
        return budgetLine;
    }
}
