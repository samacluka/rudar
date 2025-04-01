package com.rudar.missioncontrol.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.rudar.missioncontrol.models.entities.base.BTRModel;
import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.Table;
import lombok.*;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
@JsonIgnoreProperties({"hibernateLazyInitializer", "handler"})
@JsonInclude(JsonInclude.Include.NON_NULL)
@Entity
@Table(name="evaluations")
public class Evaluation extends BTRModel {

    @Column(name="expression_id", nullable=false)
    private Long expressionId;

    @Column(name="verified")
    private Boolean verified;

    @Column(name="value", precision=20)
    private Double value;

    @Column(name="error_notes")
    private String errorNotes;

    @Column(name="order_number", nullable=false)
    private Integer orderNumber;

}
