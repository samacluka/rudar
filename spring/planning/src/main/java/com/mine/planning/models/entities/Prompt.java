package com.mine.planning.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnore;
import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.mine.planning.models.entities.base.BaseModel;
import jakarta.persistence.*;
import lombok.*;

import java.util.List;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
@Entity
@Table(name="prompts")
public class Prompt extends BaseModel {

    @Column(name="search_prompt")
    private String searchPrompt;

    @Transient
    @JsonIgnore
    private double[] searchEmbedding;

    @Column(name="llm_prompt")
    private String llmPrompt;

    @Column(name="order_number", nullable=false)
    private Integer orderNumber;

    @OneToMany(mappedBy="prompt", fetch=FetchType.EAGER, cascade=CascadeType.ALL, orphanRemoval=true)
    @ToString.Exclude
    @JsonIgnoreProperties({"dataType", "uom", "prompt", "reportParameters"})
    private List<Parameter> parameters;

    @OneToMany(mappedBy="prompt")
    @ToString.Exclude
    @JsonIgnore
    private List<Answer> answers;

    @OneToMany(mappedBy="prompt")
    @ToString.Exclude
    @JsonIgnore
    private List<Similarity> similarities;

}
