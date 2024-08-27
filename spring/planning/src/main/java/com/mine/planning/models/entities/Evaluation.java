package com.mine.planning.models.entities;

import jakarta.persistence.*;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
@Entity
@Table(name="evaluations")
public class Evaluation {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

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
    private Expression expression;

    @ManyToOne
    @JoinColumn(name="uom_id")
    private UOM uom;
}
