package com.mine.planning.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnore;
import jakarta.persistence.*;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;
import java.util.Map;

@Data
@NoArgsConstructor
@AllArgsConstructor
@Entity
@Table(name="reports")
public class Report {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name="name", nullable=false, unique=true, length=100)
    private String name;

    @Basic
    @Column(name="report_status_id", nullable=false, insertable=false, updatable=false)
    private Long reportStatusId;

    @Column(name="notes")
    private String notes;

    @Column(name="is_ignored", nullable=false)
    private Boolean isIgnored;

    @JsonIgnore
    @Column(name="processing_milliseconds")
    private Integer processingMilliseconds;

    @JsonIgnore
    @Column(name="processing_cost")
    private Double processingCost;

    @ManyToOne
    @JoinColumn(name="report_status_id")
    private ReportStatus reportStatus;

    @OneToMany(mappedBy="report")
    private List<Block> blocks;

    @OneToMany(mappedBy="report")
    private List<Similarity> similarities;

    @OneToMany(mappedBy="report")
    private List<Answer> answers;

    @Transient
    private Map<Long, ReportParameter> reportParameters;

    @Transient
    private Map<Long, Evaluation> evaluations;

    @JsonIgnore
    @Transient
    private byte[] content;
}
