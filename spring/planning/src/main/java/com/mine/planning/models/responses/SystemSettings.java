package com.mine.planning.models.responses;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.Map;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class SystemSettings {
    private Boolean isDiskEnabled;
    private Map<Integer, Boolean> allowedSteps;
}
