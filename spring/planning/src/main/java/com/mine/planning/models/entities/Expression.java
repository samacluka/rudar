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
@Table(name="expressions")
public class Expression extends BaseModel  {

    @Column(name="variable_name", unique=true, length=75)
    private String variableName;

    @Column(name="display_name", length=100)
    private String displayName;

    @Column(name="short_description", length=250)
    private String shortDescription;

    @Column(name="expression")
    private String expression;

    @Basic
    @Column(name="uom_id", insertable=false, updatable=false)
    private Long uomId;

    @Column(name="order_number", nullable=false)
    private Integer orderNumber;

    @OneToMany(mappedBy="expression")
    @ToString.Exclude
    @JsonIgnore
    private List<Evaluation> evaluations;

    @ManyToOne
    @JoinColumn(name="uom_id")
    @ToString.Exclude
    @JsonIgnore //Properties({"dimension", "constants", "parameters", "expressions", "evaluations", "reportParameters"})
    private UOM uom;
}
