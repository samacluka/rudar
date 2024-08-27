package com.mine.planning.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnore;
import com.mine.planning.models.entities.base.BaseModel;
import jakarta.persistence.*;
import lombok.*;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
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

    @Basic
    @Column(name="uom_id", nullable=false, insertable=false, updatable=false)
    private Long uomId;

    @Column(name="order_number", nullable=false)
    private Integer orderNumber;

    @ManyToOne
    @JoinColumn(name="uom_id")
    @ToString.Exclude
    @JsonIgnore //Properties({"dimension", "constants", "parameters", "expressions", "evaluations", "reportParameters"})
    private UOM uom;
}
