package com.mine.planning.models.entities;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class Expression {

    private Long id;
    private String variableName;
    private String displayName;
    private String shortDescription;
    private String expression;
    private Long uomId;
    private Integer orderNumber;

}
