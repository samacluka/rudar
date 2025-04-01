package com.rudar.missioncontrol.models.filters;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.Map;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class QueryConditions {
    private String whereClause;
    private Map<String, Object> queryParams;
    private String orderBy;
}
