package com.mine.planning.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnore;
import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.mine.planning.models.entities.base.BaseModel;
import jakarta.persistence.*;
import lombok.*;

import java.util.List;
import java.util.Map;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
@Entity
@Table(name="reports")
public class Report extends BaseModel {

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
    @JsonIgnore // Properties({"reports"})
    private ReportStatus reportStatus;

    @OneToMany(mappedBy="report")
    @ToString.Exclude
    @JsonIgnoreProperties({"report", "similarities"})
    private List<Block> blocks;

    @OneToMany(mappedBy="report")
    @ToString.Exclude
    @JsonIgnoreProperties({"report", "block", "prompt"})
    private List<Similarity> similarities;

    @OneToMany(mappedBy="report")
    @ToString.Exclude
    @JsonIgnoreProperties({"report", "prompt"})
    private List<Answer> answers;

    @Transient
    @ToString.Exclude
    @JsonIgnoreProperties({"report", "parameter", "dataType", "uom"})
    private Map<Long, ReportParameter> reportParameters;

    @Transient
    @ToString.Exclude
    @JsonIgnoreProperties({"report", "expression", "uom"})
    private Map<Long, Evaluation> evaluations;

    @JsonIgnore
    @Transient
    @ToString.Exclude
    private byte[] content;
}
