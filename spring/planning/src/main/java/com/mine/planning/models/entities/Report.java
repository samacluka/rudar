package com.mine.planning.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnore;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;
import java.util.Map;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class Report {

    private Long id;
    private String name;

    private List<Block> blocks;
    private List<Similarity> similarities;
    private List<Answer> answers;

    private Map<String, ReportParameter> reportParameters;
    private Map<String, Evaluation> evaluations;

    @JsonIgnore
    private byte[] content;
}
