package com.mine.planning.models.entities;

import jakarta.persistence.*;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.Getter;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@NoArgsConstructor
@AllArgsConstructor
@Entity
@Table(name="data_types")
public class DataType {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name="name", length=250)
    private String name;

    @Column(name="abbreviation", length=50)
    private String abbreviation;

    @Column(name="description")
    private String description;

    @OneToMany(mappedBy="dataType")
    private List<Parameter> parameters;

    @OneToMany(mappedBy="dataType")
    private List<ReportParameter> reportParameters;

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
