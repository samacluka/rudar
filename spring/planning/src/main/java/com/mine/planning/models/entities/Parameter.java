package com.mine.planning.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnore;
import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.mine.planning.models.entities.base.BaseModel;
import jakarta.persistence.*;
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

    @Column(name="uom_id")
    private Long uomId;

    @Column(name="prompt_id")
    private Long promptId;

    @Column(name="order_number", nullable=false)
    private Integer orderNumber;

    @ToString.Exclude
    @JsonIgnore
    private transient DataType dataType;

    @ToString.Exclude
    @JsonIgnore
    private transient UOM uom;

    @ToString.Exclude
    @JsonIgnore
    private transient Prompt prompt;

    @OneToMany(mappedBy="parameter", fetch=FetchType.LAZY)
    @ToString.Exclude
    @JsonIgnore
    private List<ReportParameter> reportParameters;

}
