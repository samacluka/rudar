package com.mine.planning.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnore;
import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.mine.planning.models.entities.base.BaseModel;
import jakarta.persistence.*;
import lombok.*;

import java.util.Date;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
@Entity
@Table(name="report_parameters")
public class ReportParameter extends BaseModel {

    @Basic
    @Column(name="report_id", nullable=false, insertable=false, updatable=false)
    private Long reportId;

    @Basic
    @Column(name="parameter_id", nullable=false, insertable=false, updatable=false)
    private Long parameterId;

    @Basic
    @Column(name="data_type_id", nullable=false, insertable=false, updatable=false)
    private Long dataTypeId;

    @Basic
    @Column(name="uom_id", insertable=false, updatable=false)
    private Long uomId;

    @Column(name="variable_name", length=75)
    private String variableName;

    @Column(name="display_name", length=100)
    private String displayName;

    @Column(name="notes", length=300)
    private String notes;

    @Column(name="date_value")
    private Date dateValue;

    @Column(name="string_value", length=250)
    private String stringValue;

    @Column(name="number_value", length=20)
    private Double numberValue;

    @Column(name="boolean_value", length=20)
    private Boolean booleanValue;

    @ManyToOne
    @JoinColumn(name="report_id")
    @JsonIgnore
    private Report report;

    @ManyToOne
    @JoinColumn(name="parameter_id")
    @ToString.Exclude
    @JsonIgnore //Properties({"dataType", "uom", "prompt", "reportParameters"})
    private Parameter parameter;

    @ManyToOne
    @JoinColumn(name="data_type_id")
    @ToString.Exclude
    @JsonIgnore //Properties({"parameters", "reportParameters"})
    private DataType dataType;

    @ManyToOne
    @JoinColumn(name="uom_id")
    @ToString.Exclude
    @JsonIgnore //Properties({"constants", "parameters", "expressions", "evaluations", "reportParameters"})
    private UOM uom;

}
