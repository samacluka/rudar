package com.mine.planning.models.requests;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class DeleteMathRequest {
    private List<Long> constantIds;
    private List<Long> parameterIds;
    private List<Long> expressionIds;
}
