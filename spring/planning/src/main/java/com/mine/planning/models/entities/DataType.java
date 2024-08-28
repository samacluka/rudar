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

    @Getter
    public enum values {
        STRING(1L),
        DATE(2L),
        NUMBER(3L),
        BOOLEAN(4L);

        private final Long value;

        values(Long value) {
            this.value = value;
        }

    }
}
