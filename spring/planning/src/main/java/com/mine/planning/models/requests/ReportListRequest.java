package com.mine.planning.models.requests;

import com.mine.planning.models.entities.Filter;
import com.mine.planning.models.grouped.Sort;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.Map;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class ReportListRequest {

    private Map<String, Filter.AgModel> filters;
    private Sort sort;
    private Integer limit;
    private Integer offset;

}
