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
@Table(name="parameters")
public class Parameter extends BaseModel {

    @Column(name="variable_name", unique=true, length=75)
    private String variableName;

    @Column(name="display_name", length=100)
    private String displayName;

    @Column(name="short_description", length=250)
    private String shortDescription;

    @Basic
    @Column(name="data_type_id", nullable=false, insertable=false, updatable=false)
    private Long dataTypeId;

    @Basic
    @Column(name="uom_id", insertable=false, updatable=false)
    private Long uomId;

    @Basic
    @Column(name="prompt_id", insertable=false, updatable=false)
    private Long promptId;

    @Column(name="order_number", nullable=false)
    private Integer orderNumber;

    @ManyToOne
    @JoinColumn(name="data_type_id")
    @ToString.Exclude
    @JsonIgnore //Properties({"parameters", "reportParameters"})
    private DataType dataType;

    @ManyToOne
    @JoinColumn(name="uom_id")
    @ToString.Exclude
    @JsonIgnore //Properties({"dimension", "constants", "parameters", "expressions", "evaluations", "reportParameters"})
    private UOM uom;

    @ManyToOne
    @JoinColumn(name="prompt_id")
    @ToString.Exclude
    @JsonIgnore //Properties({"parameters", "answers"})
    private Prompt prompt;

    @OneToMany(mappedBy="parameter")
    @ToString.Exclude
    @JsonIgnore
    private List<ReportParameter> reportParameters;

}
