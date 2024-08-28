package com.mine.planning.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnore;
import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.mine.planning.models.entities.base.BaseModel;
import jakarta.persistence.*;
import lombok.*;

import java.util.List;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
@JsonIgnoreProperties({"hibernateLazyInitializer", "handler"})
@JsonInclude(JsonInclude.Include.NON_NULL)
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

    @ToString.Exclude
    @JsonIgnore
    private transient List<Parameter> parameters;

    public void setParameters(List<Parameter> parameters) {
        this.parameters = parameters;
        this.parameterIds = parameters.stream().map(BaseModel::getId).toList();
    }

    @ToString.Exclude
    private transient List<Long> parameterIds;

    @OneToMany(mappedBy="prompt")
    @ToString.Exclude
    @JsonIgnore
    private List<Answer> answers;

    @OneToMany(mappedBy="prompt")
    @ToString.Exclude
    @JsonIgnore
    private List<Similarity> similarities;

}
