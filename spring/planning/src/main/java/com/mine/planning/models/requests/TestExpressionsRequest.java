package com.mine.planning.models.requests;

import com.mine.planning.models.entities.Expression;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.Map;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class TestExpressionsRequest {

    Map<String, Double> availableVariables;
    Map<String, Expression> expressionsMap;

}
