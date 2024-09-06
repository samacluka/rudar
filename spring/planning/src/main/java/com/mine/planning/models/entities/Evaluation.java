package com.mine.planning.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.mine.planning.models.entities.base.BTRModel;
import jakarta.persistence.*;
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

    @Column(name="value", precision=20)
    private Double value;

    @Column(name="error_notes")
    private String errorNotes;

    @Column(name="order_number", nullable=false)
    private Integer orderNumber;

}
