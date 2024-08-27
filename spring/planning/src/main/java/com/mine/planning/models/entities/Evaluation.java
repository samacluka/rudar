package com.mine.planning.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.mine.planning.models.entities.base.BaseModel;
import jakarta.persistence.*;
import lombok.*;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
@Entity
@Table(name="evaluations")
public class Evaluation extends BaseModel {

    @Basic
    @Column(name="report_id", nullable=false, insertable=false, updatable=false)
    private Long reportId;

    @Basic
    @Column(name="expression_id", nullable=false, insertable=false, updatable=false)
    private Long expressionId;

    @Column(name="variable_name", length=75)
    private String variableName;

    @Column(name="display_name", length=100)
    private String displayName;

    @Column(name="expression")
    private String expressionString;

    @Column(name="value", precision=20)
    private Double value;

    @Basic
    @Column(name="uom_id", nullable=false, insertable=false, updatable=false)
    private Long uomId;

    @Column(name="notes")
    private String notes;

    @Column(name="order_number", nullable=false)
    private Integer orderNumber;

    @ManyToOne
    @JoinColumn(name="report_id")
    private Report report;

    @ManyToOne
    @JoinColumn(name="expression_id")
    @ToString.Exclude
    @JsonIgnoreProperties({"evaluations", "uom"})
    private Expression expression;

    @ManyToOne
    @JoinColumn(name="uom_id")
    @ToString.Exclude
    @JsonIgnoreProperties({"constants", "parameters", "expressions", "evaluations", "reportParameters"})
    private UOM uom;
}
