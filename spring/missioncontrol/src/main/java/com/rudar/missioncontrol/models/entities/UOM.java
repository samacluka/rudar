package com.rudar.missioncontrol.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.rudar.missioncontrol.models.entities.base.BaseModel;
import jakarta.persistence.*;
import lombok.*;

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

    @Column(name="symbol", length=50)
    private String symbol;

    @Basic
    @Column(name="dimension_id", insertable=false, updatable=false)
    private Long dimensionId;

    @ManyToOne
    @JoinColumn(name="dimension_id")
    @JsonIgnoreProperties("uoms")
    private Dimension dimension;

}
