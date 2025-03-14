package com.rudar.missioncontrol.models.filters;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class AgFilterModel {
    private Object filter;
    private Object filterTo;
    private String filterType; // number, text, boolean
    private String type; //
    private String dateFrom;
    private String dateTo;

    private List<AgFilterModel> conditions;
    private String operator; // AND, OR
}
