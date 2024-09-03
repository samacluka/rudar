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
@Table(name="data_types")
public class DataType extends BaseModel {

    public final static Long STRING = 1L;
    public final static Long DATE = 2L;
    public final static Long NUMBER = 3L;
    public final static Long BOOLEAN = 4L;

    @Column(name="name", length=250)
    private String name;

    @Column(name="abbreviation", length=50)
    private String abbreviation;

    @Column(name="description")
    private String description;

    @ToString.Exclude
    @JsonIgnore
    private transient List<Parameter> parameters;

    @ToString.Exclude
    @JsonIgnore
    private transient List<ReportParameter> reportParameters;
}
