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
@Table(name="report_statuses")
public class ReportStatus {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name="name", length=50)
    private String name;

    @Column(name="description", length=100)
    private String description;

    @OneToMany(mappedBy="reportStatus")
    private List<Report> reports;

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
