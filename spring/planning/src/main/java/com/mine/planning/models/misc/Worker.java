package com.mine.planning.models.misc;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.Map;

@Data
@AllArgsConstructor
@NoArgsConstructor
public class Worker {
    private String name;
    private String presentationName;
    private String node;
    private Boolean active;
    private Map<Integer, Boolean> allowedSteps;
}
