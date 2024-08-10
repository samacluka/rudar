package com.mine.planning.models.responses;

import com.mine.planning.models.entities.Report;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class ReportListResponse {
    private List<Report> reports;
    private Integer totalNumReports;
}
