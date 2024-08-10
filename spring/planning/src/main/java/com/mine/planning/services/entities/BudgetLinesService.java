package com.mine.planning.services.entities;

import com.mine.planning.mappers.BudgetLineRowMapper;
import com.mine.planning.models.entities.Budget;
import com.mine.planning.models.entities.BudgetLine;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

import java.sql.*;
import java.util.*;
import java.util.stream.Collectors;

@Service
public class BudgetLinesService {

    private static final Logger LOG = LoggerFactory.getLogger(BudgetLinesService.class);

    @Autowired
    private JdbcTemplate db;

    @Autowired
    private Connection connection;

    // ALL
    public boolean consolidateBudgetLines(Budget budget, Collection<BudgetLine> budgetLines) throws SQLException{
        if(budgetLines == null || budgetLines.isEmpty()) return true;

        List<Long> existingIds = getBudgetLinesByBudgetId(budget.getId()).stream().map(BudgetLine::getId).toList();

        List<BudgetLine> toCreate = new ArrayList<>();
        List<BudgetLine> toUpdate = new ArrayList<>();
        List<Long> toDeleteIds = new ArrayList<>(existingIds);

        for(BudgetLine budgetLine : budgetLines){
            if(budgetLine.getId() <= 0){
                budgetLine.setBudgetId(budget.getId());
                toCreate.add(budgetLine);
            }
            else if(budgetLine.getId() > 0){
                toDeleteIds.remove(budgetLine.getId());
                toUpdate.add(budgetLine);
            }
        }

        boolean success = createBudgetLines(buildTree(toCreate));
        success = success && updateBudgetLines(buildTree(toUpdate));
        success = success && deleteBudgetLines(toDeleteIds);

        return success;
    }

    // CREATE
    private boolean createBudgetLines(Collection<BudgetLine> budgetLines) throws SQLException {
        if(budgetLines == null || budgetLines.isEmpty()) return true;

        PreparedStatement statement = connection.prepareStatement("INSERT INTO budget_lines (budget_id, parent_id, title, rate, quantity, line_total, notes, line_num) VALUES (?, ?, ?, ?, ?, ?, ?, ?)");

        for (BudgetLine budgetLine : budgetLines) {
            statement.setLong(1, budgetLine.getBudgetId());
            if(budgetLine.getParentId() == null || budgetLine.getParentId() <= 0) statement.setNull(2, Types.BIGINT);
            else statement.setLong(2, budgetLine.getParentId());
            statement.setString(3, budgetLine.getTitle());
            statement.setDouble(4, budgetLine.getRate());
            statement.setDouble(5, budgetLine.getQuantity());
            statement.setDouble(6, budgetLine.getLineTotal());
            statement.setString(7, budgetLine.getNotes());
            statement.setInt(8, budgetLine.getLineNum());
            statement.addBatch();
        }

        int[] insertCounts = statement.executeBatch();

        boolean success = Arrays.stream(insertCounts).allMatch(c -> c == 1);

        if(success) {
            Map<Integer, Long> idsByLineNum = getLastNCreatedBudgetLines(budgetLines.size()).stream().collect(Collectors.toMap(BudgetLine::getLineNum, BudgetLine::getId));
            for (BudgetLine parent : budgetLines) {
                if(success && parent.getChildren() != null) {
                    parent.getChildren().forEach(child -> child.setParentId( idsByLineNum.get(parent.getLineNum()) ));
                    success = createBudgetLines(parent.getChildren());
                }
            }
        }

        return success;
    }


    // READ
    public List<BudgetLine> getBudgetLinesByBudgetId(long budgetId) {
        try {
            return db.query("SELECT * FROM budget_lines WHERE deleted_at IS NULL AND budget_id = ? ORDER BY line_num", new Object[]{budgetId}, new int[]{Types.BIGINT}, new BudgetLineRowMapper());
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }

    public List<BudgetLine> getLastNCreatedBudgetLines(int n){
        try {
            return db.query("SELECT * FROM budget_lines ORDER BY id DESC LIMIT ?", new Object[]{n}, new int[]{Types.INTEGER}, new BudgetLineRowMapper());
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }

    // UPDATE
    private boolean updateBudgetLines(Collection<BudgetLine> budgetLines) throws SQLException {
        if(budgetLines == null || budgetLines.isEmpty()) return true;

        PreparedStatement statement = connection.prepareStatement("UPDATE budget_lines SET budget_id = ?, parent_id = ?, title = ?, rate = ?, quantity = ?, line_total = ?, notes = ?, line_num = ?  WHERE id = ?");

        for (BudgetLine budgetLine : budgetLines) {
            statement.setLong(1, budgetLine.getBudgetId());
            if(budgetLine.getParentId() == null || budgetLine.getParentId() <= 0) statement.setNull(2, Types.BIGINT);
            else statement.setLong(2, budgetLine.getParentId());
            statement.setString(3, budgetLine.getTitle());
            statement.setDouble(4, budgetLine.getRate());
            statement.setDouble(5, budgetLine.getQuantity());
            statement.setDouble(6, budgetLine.getLineTotal());
            statement.setString(7, budgetLine.getNotes());
            statement.setInt(8, budgetLine.getLineNum());
            statement.setLong(9, budgetLine.getId());
            statement.addBatch();
        }

        int[] updateCounts = statement.executeBatch();

        boolean success = Arrays.stream(updateCounts).allMatch(c -> c == 1);
        if(success){
            for(BudgetLine budgetLine : budgetLines){
                success = success && updateBudgetLines(budgetLine.getChildren());
            }
        }

        return success;
    }

    // DESTROY
    private boolean deleteBudgetLines(Collection<Long> budgetLineIds) throws SQLException {
        if(budgetLineIds == null || budgetLineIds.isEmpty()) return true;
        budgetLineIds = budgetLineIds.stream().filter(Objects::nonNull).toList();
        if(budgetLineIds.isEmpty()) return true;

        PreparedStatement statement = connection.prepareStatement("UPDATE budget_lines SET deleted_at = NOW() WHERE id = ?");

        for (Long budgetLineId : budgetLineIds) {
            statement.setLong(1, budgetLineId);
            statement.addBatch();
        }

        int[] updateCounts = statement.executeBatch();

        return Arrays.stream(updateCounts).allMatch(c -> c == 1);
    }

    // HELPERS
    private static List<BudgetLine> buildTree(Collection<BudgetLine> lines) {
        if (lines == null) return Collections.emptyList();

        Map<Long, List<BudgetLine>> map = new HashMap<>();
        for (BudgetLine line : lines) {
            map.putIfAbsent(line.getParentId(), new ArrayList<>());
            map.get(line.getParentId()).add(line);
        }

        List<BudgetLine> roots = map.get(0L);
        if (roots == null) return new ArrayList<>(lines);

        List<BudgetLine> tree = new ArrayList<>(roots);
        for (BudgetLine root : roots) {
            buildTreeRecursive(root, map);
        }

        return tree;
    }

    private static void buildTreeRecursive(BudgetLine parent, Map<Long, List<BudgetLine>> map) {
        List<BudgetLine> children = map.get(parent.getId());
        if (children != null) {
            parent.setChildren(new ArrayList<>(children));
            for (BudgetLine child : children) {
                buildTreeRecursive(child, map);
            }
        } else {
            parent.setChildren(new ArrayList<>());
        }
    }
}
