package com.rudar.missioncontrol.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.rudar.missioncontrol.models.entities.base.BTRModel;
import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.Table;
import lombok.*;

import java.time.LocalDate;
import java.util.Objects;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
@JsonIgnoreProperties({"hibernateLazyInitializer", "handler"})
@JsonInclude(JsonInclude.Include.NON_NULL)
@Entity
@Table(name="evaluations")
public class Evaluation extends BTRModel {

    @Column(name="expression_id", nullable=false)
    private Long expressionId;

    @Column(name="data_type_id", nullable=false)
    private Long dataTypeId;

    @Column(name="verified")
    private Boolean verified;

    @Column(name="date_value")
    private LocalDate dateValue;

    @Column(name="string_value")
    private String stringValue;

    @Column(name="number_value", precision=20)
    private Double numberValue;

    @Column(name="boolean_value")
    private Boolean booleanValue;

    @Column(name="error_notes")
    private String errorNotes;

    @Column(name="order_number", nullable=false)
    private Integer orderNumber;

    public Object getValue() {
        if(Objects.equals(this.dataTypeId, DataType.BOOLEAN)) return this.booleanValue;
        else if(Objects.equals(this.dataTypeId, DataType.NUMBER)) return this.numberValue;
        else if(Objects.equals(this.dataTypeId, DataType.STRING)) return this.stringValue;
        else if(Objects.equals(this.dataTypeId, DataType.DATE)) return this.dateValue;
        else return null;
    }

}
