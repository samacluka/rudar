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
@Table(name="constants")
public class Constant extends BaseModel {

    @Column(name="variable_name", unique=true, length=75)
    private String variableName;

    @Column(name="display_name", length=100)
    private String displayName;

    @Column(name="short_description", length=250)
    private String shortDescription;

    @Column(name="value", precision=20)
    private Double value;

    @Column(name="uom_id", nullable=false)
    private Long uomId;

    @Column(name="order_number", nullable=false)
    private Integer orderNumber;

}
