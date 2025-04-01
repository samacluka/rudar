package com.rudar.missioncontrol.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.rudar.missioncontrol.models.entities.base.BTRModel;
import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.Table;
import jakarta.persistence.Transient;
import lombok.*;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
@JsonIgnoreProperties({"hibernateLazyInitializer", "handler"})
@JsonInclude(JsonInclude.Include.NON_NULL)
@Entity
@Table(name="similarities")
public class Similarity extends BTRModel {

    @Column(name="block_id", nullable=false)
    private Long blockId;

    @Column(name="prompt_id", nullable=false)
    private Long promptId;

    @Column(name="relatedness", precision=16)
    private Double relatedness;

    @Transient
    @ToString.Exclude
    @JsonIgnoreProperties({"report", "similarities"})
    private Block block;

    @Transient
    @ToString.Exclude
    @JsonIgnoreProperties({"parameters", "answers"})
    private Prompt prompt;

}
