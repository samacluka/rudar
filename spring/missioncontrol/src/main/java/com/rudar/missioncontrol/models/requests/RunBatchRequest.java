package com.rudar.missioncontrol.models.requests;

import com.rudar.missioncontrol.models.filters.ListQuery;
import lombok.*;

import java.util.Set;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
public class RunBatchRequest {

    private String name;

    @ToString.Exclude
    private Set<Long> reportIds;

    @ToString.Exclude
    private Set<Long> promptIds;

    @ToString.Exclude
    private ListQuery listQuery;

    private Integer startStepId;
    private Integer endStepId;
    private String workerName;

}
