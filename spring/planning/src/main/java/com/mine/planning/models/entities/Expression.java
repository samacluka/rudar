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
@Table(name="expressions")
public class Expression {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name="variable_name", unique=true, length=75)
    private String variableName;

    @Column(name="display_name", length=100)
    private String displayName;

    @Column(name="short_description", length=250)
    private String shortDescription;

    @Column(name="expression")
    private String expression;

    @Basic
    @Column(name="uom_id", insertable=false, updatable=false)
    private Long uomId;

    @Column(name="order_number", nullable=false)
    private Integer orderNumber;

    @OneToMany(mappedBy="expression")
    private List<Evaluation> evaluations;

    @ManyToOne
    @JoinColumn(name="uom_id")
    private UOM uom;
}
