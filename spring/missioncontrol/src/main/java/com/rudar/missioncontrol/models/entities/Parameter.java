package com.rudar.missioncontrol.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.rudar.missioncontrol.models.entities.base.BaseModel;
import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.Table;
import lombok.*;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
@JsonIgnoreProperties({"hibernateLazyInitializer", "handler"})
@JsonInclude(JsonInclude.Include.NON_NULL)
@Entity
@Table(name="parameters")
public class Parameter extends BaseModel {

    @Column(name="variable_name", unique=true, length=75)
    private String variableName;

    @Column(name="display_name", length=100)
    private String displayName;

    @Column(name="short_description", length=250)
    private String shortDescription;

    @Column(name="data_type_id", nullable=false)
    private Long dataTypeId;

    @Column(name="prompt_id")
    private Long promptId;

    @Column(name="uom_id")
    private Long uomId;

    @Column(name="dimension_id")
    private Long dimensionId;

    @Column(name="order_number", nullable=false)
    private Integer orderNumber;

    private transient Boolean updatable;

}
