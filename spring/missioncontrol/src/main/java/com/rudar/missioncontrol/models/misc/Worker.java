package com.rudar.missioncontrol.models.misc;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.HashMap;
import java.util.Map;

import static com.rudar.missioncontrol.models.entities.Step.STEP_QUEUE_MAP;

@Data
@AllArgsConstructor
@NoArgsConstructor
public class Worker {

    public static final String ANY_WORKER = "any_worker";

    private String name;
    private String presentationName;
    private Boolean active;
    private Map<Integer, Boolean> allowedSteps;

    public static Worker getAnyWorker() {
        Worker any = new Worker();
        any.setName(ANY_WORKER);
        any.setPresentationName("Any (first available)");
        any.setActive(true);
        Map<Integer, Boolean> allSteps = new HashMap<>();
        for (Long stepId : STEP_QUEUE_MAP.keySet()) {
            allSteps.put(stepId.intValue(), true);
        }
        any.setAllowedSteps(allSteps);
        return any;
    }
}
