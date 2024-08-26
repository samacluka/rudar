package com.mine.planning.models.entities;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class Parameter {

    private Long id;
    private String variableName;
    private String displayName;
    private String shortDescription;
    private Long dataTypeId;
    private Long uomId;
    private Long promptId;
    private Integer orderNumber;

}
