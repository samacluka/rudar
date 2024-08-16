package com.mine.planning.models.requests;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class Filter {

    private String filterType;
    private String type;
    private Object filter;
    private String operator;
    private List<Filter> conditions;

}
