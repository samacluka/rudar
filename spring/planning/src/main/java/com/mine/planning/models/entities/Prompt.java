package com.mine.planning.models.entities;

import jakarta.persistence.*;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@NoArgsConstructor
@AllArgsConstructor
@Entity
@Table(name="prompts")
public class Prompt {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name="search_prompt")
    private String searchPrompt;

    @Transient
    private double[] searchEmbedding;

    @Column(name="llm_prompt")
    private String llmPrompt;

    @Column(name="order_number", nullable=false)
    private Integer orderNumber;

    @OneToMany(mappedBy="prompt")
    private List<Parameter> parameters;

    @OneToMany(mappedBy="prompt")
    private List<Answer> answers;

    @Transient
    private List<Long> parameterIds;

}
