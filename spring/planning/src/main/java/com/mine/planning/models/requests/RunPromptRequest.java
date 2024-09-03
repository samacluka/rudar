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
public class RunPromptRequest {

    @ToString.Exclude
    List<Report> reports;

    @ToString.Exclude
    List<Long> promptIds;

    @ToString.Exclude
    ListQuery listQuery;

}
