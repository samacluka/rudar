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

    @Column(name="variable_name", length=75)
    private String variableName;

    @Column(name="display_name", length=100)
    private String displayName;

    @Column(name="expression")
    private String expressionString;

    @Column(name="value", precision=20)
    private Double value;

    @Column(name="uom_id", nullable=false)
    private Long uomId;

    @Column(name="notes")
    private String notes;

    @Column(name="order_number", nullable=false)
    private Integer orderNumber;

}
