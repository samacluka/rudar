package com.mine.planning.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnore;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class Filter {

    private Long id;

    @JsonIgnore
    private String modelString;
    private AgModel model;
    private String hash;
    private Boolean favourite;

    @Data
    @NoArgsConstructor
    @AllArgsConstructor
    public static class AgModel {
        private Object filter;
        private Object filterTo;
        private String filterType;
        private String type;
        private String dateFrom;
        private String dateTo;

        private List<Filter.AgModel> conditions;
        private String operator;
    }

}
