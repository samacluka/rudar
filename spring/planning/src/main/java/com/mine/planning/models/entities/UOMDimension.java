package com.mine.planning.models.entities;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class UOMDimension {
    private Long id;
    private String name;
    private String pintName;
    private Boolean fromPint;
}
