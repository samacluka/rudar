package com.mine.planning.models.entities;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class UOM {
    private Long id;
    private String name;
    private String pintName;
    private String symbol;
    private String pintSymbol;
    private Long uomDimensionId;
    private Boolean fromPint;

    private UOMDimension uomDimension;
}
