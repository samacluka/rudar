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
@Table(name="report_statuses")
public class ReportStatus extends BaseModel {

    @Column(name="name", length=50)
    private String name;

    @Column(name="description", length=100)
    private String description;

    @ToString.Exclude
    @JsonIgnore
    private transient List<Report> reports;

    @Getter
    public enum values {
        UNPROCESSED(1L),
        PROCESSING(2L),
        PROCESSED(3L),
        FAILED(4L);

        private final Long value;

        values(Long value) {
            this.value = value;
        }

    }
}
