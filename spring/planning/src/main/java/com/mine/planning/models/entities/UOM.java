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
@Table(name="uoms")
public class UOM {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name="name", length=100)
    private String name;

    @Column(name="pint_name", length=100)
    private String pintName;

    @Column(name="symbol", length=50)
    private String symbol;

    @Column(name="pint_symbol", length=50)
    private String pintSymbol;

    @Column(name="from_pint")
    private Boolean fromPint;

    @Basic
    @Column(name="dimension_id", insertable=false, updatable=false)
    private Long dimensionId;

    @ManyToOne
    @JoinColumn(name="dimension_id")
    private Dimension dimension;

    @OneToMany(mappedBy="uom")
    private List<Constant> constants;

    @OneToMany(mappedBy="uom")
    private List<Parameter> parameters;

    @OneToMany(mappedBy="uom")
    private List<Expression> expressions;

    @OneToMany(mappedBy="uom")
    private List<Evaluation> evaluations;

    @OneToMany(mappedBy="uom")
    private List<ReportParameter> reportParameters;
}
