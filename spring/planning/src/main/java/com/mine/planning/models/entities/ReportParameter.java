package com.mine.planning.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnore;
import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.mine.planning.models.entities.base.BaseModel;
import jakarta.persistence.*;
import lombok.*;

import java.util.Date;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
@JsonIgnoreProperties({"hibernateLazyInitializer", "handler"})
@JsonInclude(JsonInclude.Include.NON_NULL)
@Entity
@Table(name="report_parameters")
public class ReportParameter extends BaseModel {

    @Column(name="report_id", nullable=false)
    private Long reportId;

    @Column(name="parameter_id", nullable=false)
    private Long parameterId;

    @Column(name="data_type_id", nullable=false)
    private Long dataTypeId;

    @Column(name="uom_id")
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

    @Column(name="boolean_value")
    private Boolean booleanValue;

    @ToString.Exclude
    @JsonIgnore
    private transient Report report;

    @ToString.Exclude
    @JsonIgnore
    private transient Parameter parameter;

    @ToString.Exclude
    @JsonIgnore
    private transient DataType dataType;

    @ToString.Exclude
    @JsonIgnore
    private transient UOM uom;

}
