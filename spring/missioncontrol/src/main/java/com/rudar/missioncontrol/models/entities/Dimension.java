package com.rudar.missioncontrol.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnore;
import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.rudar.missioncontrol.models.entities.base.BaseModel;
import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.OneToMany;
import jakarta.persistence.Table;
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
@Table(name="dimensions")
public class Dimension extends BaseModel {

    @Column(name="name", length=100)
    private String name;

    @Column(name="pint_name", length=100)
    private String pintName;

    @Column(name="from_pint")
    private Boolean fromPint;

    @OneToMany(mappedBy="dimension")
    @ToString.Exclude
    @JsonIgnore
    private List<UOM> uoms;
}
