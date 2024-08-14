package com.mine.planning.models.entities;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class Evaluation {

    private Long id;
    private Long reportId;
    private Long expressionId;
    private String variableName;
    private String displayName;
    private String expression;
    private Double value;
    private Long uomId;
    private String notes;
    private Integer orderNumber;

}
