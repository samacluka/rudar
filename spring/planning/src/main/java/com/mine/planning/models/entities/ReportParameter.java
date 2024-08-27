package com.mine.planning.models.entities;

import jakarta.persistence.*;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.Date;

@Data
@NoArgsConstructor
@AllArgsConstructor
@Entity
@Table(name="report_parameters")
public class ReportParameter {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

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
    private Report report;

    @ManyToOne
    @JoinColumn(name="parameter_id")
    private Parameter parameter;

    @ManyToOne
    @JoinColumn(name="data_type_id")
    private DataType dataType;

    @ManyToOne
    @JoinColumn(name="uom_id")
    private UOM uom;

}
