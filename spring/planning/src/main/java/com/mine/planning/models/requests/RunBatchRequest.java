package com.mine.planning.models.requests;

import com.mine.planning.models.entities.Report;
import com.mine.planning.models.filters.ListQuery;
import lombok.*;

import java.util.List;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
public class RunBatchRequest {

    private String name;

    @ToString.Exclude
    private List<Report> reports;

    @ToString.Exclude
    private List<Long> reportIds;

    @ToString.Exclude
    private List<Long> promptIds;

    @ToString.Exclude
    private ListQuery listQuery;

    private Integer startStepId;
    private Integer endStepId;
    private String workerName;

}
