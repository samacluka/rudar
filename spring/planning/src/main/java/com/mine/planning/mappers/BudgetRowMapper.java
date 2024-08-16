package com.mine.planning.mappers;

import com.mine.planning.models.entities.Budget;
import org.springframework.jdbc.core.RowMapper;
import java.sql.ResultSet;
import java.sql.SQLException;

import static com.mine.planning.utils.RowMapperUtil.*;

public class BudgetRowMapper implements RowMapper<Budget> {
    @Override
    public Budget mapRow(ResultSet rs, int rowNum) throws SQLException {
        Budget budget = new Budget();
        budget.setId(getLong(rs,"id"));
        budget.setTitle(getString(rs,"title"));
        budget.setTotal(getDouble(rs,"total"));
        budget.setLocationId(getLong(rs,"location_id"));
        budget.setTemplate(getBoolean(rs,"is_template"));
        return budget;
    }
}

