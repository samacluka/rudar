package com.mine.planning.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnore;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class Report {

    private Long id;
    private String name;

    private List<Block> blocks;
    private List<Similarity> similarities;
    private List<Answer> answers;

    @JsonIgnore
    private byte[] content;
}
