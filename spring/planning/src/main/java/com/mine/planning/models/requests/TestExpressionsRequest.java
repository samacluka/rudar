package com.mine.planning.models.requests;

import com.mine.planning.models.entities.Expression;
import lombok.*;

import java.util.Map;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
public class TestExpressionsRequest {

    @ToString.Exclude
    Map<String, Double> availableVariables;

    @ToString.Exclude
    Map<String, Expression> expressionsMap;

}
