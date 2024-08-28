package com.mine.planning.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnore;
import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.mine.planning.models.entities.base.BaseModel;
import jakarta.persistence.*;
import lombok.*;

import java.util.List;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
@JsonIgnoreProperties({"hibernateLazyInitializer", "handler"})
@JsonInclude(JsonInclude.Include.NON_NULL)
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

    @ManyToOne
    @JoinColumn(name="dimension_id")
    @JsonIgnoreProperties("uoms")
    private Dimension dimension;

    @ToString.Exclude
    @JsonIgnore
    private transient List<Constant> constants;

    @ToString.Exclude
    @JsonIgnore
    private transient List<Parameter> parameters;

    @ToString.Exclude
    @JsonIgnore
    private transient List<Expression> expressions;

    @ToString.Exclude
    @JsonIgnore
    private transient List<Evaluation> evaluations;

    @ToString.Exclude
    @JsonIgnore
    private transient List<ReportParameter> reportParameters;
}
