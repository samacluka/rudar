package com.rudar.missioncontrol.models.responses;

import com.rudar.missioncontrol.models.entities.Batch;
import com.rudar.missioncontrol.models.entities.Prompt;
import com.rudar.missioncontrol.models.entities.Task;
import lombok.*;

import java.util.List;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
public class BatchOverviewResponse {

    private Batch batch;

    @ToString.Exclude
    private List<Prompt> prompts;

    private Integer failed;
    private Integer cancelled;
    private Integer completed;
    private Integer remaining;
    private Integer total;

    @ToString.Exclude
    private ListResponse<Task> tasks;
}
