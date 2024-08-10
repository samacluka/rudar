package com.mine.planning.services.entities;

import com.mine.planning.models.entities.Budget;
import com.mine.planning.models.entities.BudgetLine;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.SQLException;
import java.sql.Types;
import java.util.*;

import com.mine.planning.mappers.BudgetRowMapper;

@Service
public class BudgetsService {

    private static final Logger LOG = LoggerFactory.getLogger(BudgetsService.class);

    @Autowired
    private JdbcTemplate db;

    @Autowired
    private Connection connection;

    @Autowired
    private BudgetLinesService budgetLinesService;

    // READ
    public Budget getLastCreatedBudget(){
        try {
            return db.queryForObject("SELECT * FROM budgets WHERE deleted_at IS NULL ORDER BY id DESC LIMIT 1", new BudgetRowMapper());
        } catch(DataAccessException e) {
            LOG.error(e.getMessage());
            return null;
        }
    }

    public List<Budget> getBudgetList(){
        try {
            return db.query("SELECT * FROM budgets WHERE deleted_at IS NULL ORDER BY id", new BudgetRowMapper());
        } catch(DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }

    public Budget getBudgetWithLinesById(long id) {
        Budget budget = getBudgetById(id);
        if (budget == null) return null;
        List<BudgetLine> budgetLines = budgetLinesService.getBudgetLinesByBudgetId(id);
        budget.setLines(budgetLines);
        return budget;
    }

    private Budget getBudgetById(long id) {
        try {
            return db.queryForObject("SELECT * FROM budgets WHERE id = ?", new Object[]{id}, new int[]{Types.BIGINT}, new BudgetRowMapper());
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return null;
        }
    }

    // CREATE / UPDATE
    public Budget createOrUpdateBudget(Budget budget){
        boolean success;
        List<BudgetLine> lines = new ArrayList<>(budget.getLines());
        try {
            connection.setAutoCommit(false);

            PreparedStatement statement = getPrepareStatement(budget);
            success = statement.executeUpdate() > 0;
            if(success) {
                if(budget.isCreate()) budget = getLastCreatedBudget();
                success = budgetLinesService.consolidateBudgetLines(budget, lines);
            }

            if (!success) {
                connection.rollback();
                return null;
            }

            connection.commit();
        } catch (SQLException e) {
            LOG.error(e.getMessage());

            try {
                connection.rollback();
            } catch (SQLException rollbackException) {
                LOG.error(rollbackException.getMessage());
            }
        } finally {
            try {
                connection.setAutoCommit(true);
            } catch (SQLException e) {
                LOG.error(e.getMessage());
            }
        }

        return getBudgetWithLinesById(budget.getId());
    }

    private PreparedStatement getPrepareStatement(Budget budget) throws SQLException {
        if(budget.isCreate()) {
            PreparedStatement statement = connection.prepareStatement("INSERT INTO budgets (title, total, location_id, is_template) VALUES (?, ?, ?, ?)");

            statement.setString(1, budget.getTitle());
            statement.setDouble(2, sumLineTotals(budget.getLines()));
            statement.setLong(3, budget.getLocationId());
            statement.setBoolean(4, budget.isTemplate());

            return statement;
        }
        else if(budget.isUpdate()){
            PreparedStatement statement = connection.prepareStatement("UPDATE budgets SET title = ?, total = ?, location_id = ?, is_template = ? WHERE id = ?");

            statement.setString(1, budget.getTitle());
            statement.setDouble(2, sumLineTotals(budget.getLines()));
            statement.setLong(3, budget.getLocationId());
            statement.setBoolean(4, budget.isTemplate());
            statement.setLong(5, budget.getId());

            return statement;
        }
        else {
            throw new RuntimeException("Mismatching budgets");
        }
    }

    // DESTROY
    public boolean deleteBudgets(Collection<Long> budgetIds) {
        if(budgetIds == null || budgetIds.isEmpty()) return true;
        budgetIds = budgetIds.stream().filter(Objects::nonNull).toList();
        if(budgetIds.isEmpty()) return true;

        try {
            connection.setAutoCommit(false);
            PreparedStatement statement = connection.prepareStatement("UPDATE budgets SET deleted_at = NOW() WHERE id = ?");

            for (Long budgetId : budgetIds) {
                statement.setLong(1, budgetId);
                statement.addBatch();
            }

            int[] updateCounts = statement.executeBatch();

            if (Arrays.stream(updateCounts).allMatch(c -> c != 1)) {
                connection.rollback();
                return false;
            }

            connection.commit();
            return true;
        } catch (SQLException e) {
            LOG.error(e.getMessage());
        }
        return false;
    }

    // HELPERS
    private static double sumLineTotals(Collection<BudgetLine> budgetLines){
        double total = 0d;
        if (budgetLines != null) {
            for(BudgetLine line : budgetLines){
                if(line.getChildren() == null || line.getChildren().isEmpty()) {
                    total += line.getLineTotal();
                }
                else {
                    total += sumLineTotals(line.getChildren());
                }
            }
        }
        return total;
    }
}
