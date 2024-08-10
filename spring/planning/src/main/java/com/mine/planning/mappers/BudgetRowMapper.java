package com.mine.planning.mappers;

import com.mine.planning.models.entities.Budget;
import org.springframework.jdbc.core.RowMapper;
import java.sql.ResultSet;
import java.sql.SQLException;

public class BudgetRowMapper implements RowMapper<Budget> {
    @Override
    public Budget mapRow(ResultSet rs, int rowNum) throws SQLException {
        Budget budget = new Budget();
        budget.setId(rs.getLong("id"));
        budget.setTitle(rs.getString("title"));
        budget.setTotal(rs.getDouble("total"));
        budget.setLocationId(rs.getLong("location_id"));
        budget.setTemplate(rs.getBoolean("is_template"));
        return budget;
    }
}

