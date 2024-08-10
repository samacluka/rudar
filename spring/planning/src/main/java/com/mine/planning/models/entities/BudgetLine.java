package com.mine.planning.models.entities;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class BudgetLine {
    private long id; // unique ID
    private long budgetId; // non-null
    private Long parentId; // nullable
    private String title;
    private Double rate;
    private Double quantity;
    private Double lineTotal;
    private String notes;
    private int lineNum;

    // non-persistent
    private List<BudgetLine> children;
}
