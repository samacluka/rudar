package com.mine.planning.controllers;

import com.mine.planning.models.entities.Budget;
import com.mine.planning.services.entities.BudgetsService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Set;

@RestController
@RequestMapping("/api/budgets")
public class BudgetController {

    @Autowired
    private BudgetsService budgetsService;

    @GetMapping
    public List<Budget> getBudgetList(){
        return budgetsService.getBudgetList();
    }

    @GetMapping("/{id}")
    public ResponseEntity<Budget> getBudgetById(@PathVariable Long id) {
        Budget budget = budgetsService.getBudgetWithLinesById(id);
        if (budget != null) {
            return new ResponseEntity<>(budget, HttpStatus.OK);
        } else {
            return new ResponseEntity<>(HttpStatus.NOT_FOUND);
        }
    }

    @PostMapping
    public ResponseEntity<Budget> createBudget(@RequestBody Budget budget) {
        budget = budgetsService.createOrUpdateBudget(budget);
        if(budget != null) {
            return new ResponseEntity<>(budget, HttpStatus.OK);
        }
        else {
            return new ResponseEntity<>(HttpStatus.INTERNAL_SERVER_ERROR);
        }
    }

    // Delete a budget
    @DeleteMapping
    public ResponseEntity<Boolean> deleteBudgets(@RequestBody Set<Long> ids) {
        return new ResponseEntity<>(budgetsService.deleteBudgets(ids), HttpStatus.OK);
    }

}
