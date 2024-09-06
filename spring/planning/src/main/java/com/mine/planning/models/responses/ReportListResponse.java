package com.mine.planning.models.responses;

import com.mine.planning.models.entities.Report;
import lombok.*;

import java.util.List;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
public class ReportListResponse {
    @ToString.Exclude
    private List<Report> reports;

    @ToString.Exclude
    private Integer totalNumReports;
}
