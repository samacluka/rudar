package com.mine.planning.models.requests;

import com.fasterxml.jackson.annotation.JsonProperty;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class MathDeleteRequest {
    private Long constantIds;
    private Long parameterIds;
    private Long expressionIds;
}
