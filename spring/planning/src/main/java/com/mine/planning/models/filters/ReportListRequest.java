package com.mine.planning.models.filters;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;
import java.util.Map;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class ReportListRequest {

    private Map<String, AgFilterModel> filterModels;
    private List<AgSortModel> sortModels;
    private Integer limit;
    private Integer offset;

}
