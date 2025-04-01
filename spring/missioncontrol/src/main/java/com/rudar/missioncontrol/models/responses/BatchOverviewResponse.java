package com.rudar.missioncontrol.models.responses;

import com.rudar.missioncontrol.models.entities.Batch;
import com.rudar.missioncontrol.models.entities.Task;
import lombok.*;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
public class BatchOverviewResponse {

    private Batch batch;

    private Integer failed;
    private Integer cancelled;
    private Integer completed;
    private Integer remaining;
    private Integer total;

    @ToString.Exclude
    private ListResponse<Task> tasks;
}
