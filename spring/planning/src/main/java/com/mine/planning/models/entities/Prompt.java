package com.mine.planning.models.entities;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class Prompt {

    private Long id;
    private String searchPrompt;
    private double[] searchEmbedding;
    private String llmPrompt;
    private String llmOutputFormat;
    private Integer orderNum;

    private List<Long> parameterIds;

}
