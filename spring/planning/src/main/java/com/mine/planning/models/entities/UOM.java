package com.mine.planning.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnore;
import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.mine.planning.models.entities.base.BaseModel;
import jakarta.persistence.*;
import lombok.*;

import java.util.List;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
@Entity
@Table(name="uoms")
public class UOM extends BaseModel {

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

    @ManyToOne(fetch=FetchType.EAGER)
    @JoinColumn(name="dimension_id")
    @JsonIgnoreProperties("uoms")
    private Dimension dimension;

    @OneToMany(mappedBy="uom")
    @ToString.Exclude
    @JsonIgnore
    private List<Constant> constants;

    @OneToMany(mappedBy="uom")
    @ToString.Exclude
    @JsonIgnore
    private List<Parameter> parameters;

    @OneToMany(mappedBy="uom")
    @ToString.Exclude
    @JsonIgnore
    private List<Expression> expressions;

    @OneToMany(mappedBy="uom")
    @ToString.Exclude
    @JsonIgnore
    private List<Evaluation> evaluations;

    @OneToMany(mappedBy="uom")
    @ToString.Exclude
    @JsonIgnore
    private List<ReportParameter> reportParameters;
}
