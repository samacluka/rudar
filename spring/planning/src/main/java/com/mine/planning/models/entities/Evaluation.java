package com.mine.planning.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnore;
import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.mine.planning.models.entities.base.BaseModel;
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
public class Evaluation extends BaseModel {

    @Column(name="report_id", nullable=false)
    private Long reportId;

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

    @ToString.Exclude
    @JsonIgnore
    private transient Report report;

    @ToString.Exclude
    @JsonIgnoreProperties({"evaluations", "uom"})
    private transient Expression expression;

    @ToString.Exclude
    @JsonIgnore
    private transient UOM uom;
}
