package com.mine.planning.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnore;
import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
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
@JsonIgnoreProperties({"hibernateLazyInitializer", "handler"})
@JsonInclude(JsonInclude.Include.NON_NULL)
@Entity
@Table(name="reports", uniqueConstraints=@UniqueConstraint(columnNames={"path", "name"}))
public class Report extends BaseModel {

    @Column(name="path", nullable=false, unique=true, updatable=false, length=300)
    private String path;

    @Column(name="name", nullable=false, unique=true, updatable=false, length=100)
    private String name;

    @Column(name="report_status_id", nullable=false)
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

    @ToString.Exclude
    private transient ReportStatus reportStatus;

    @OneToMany(mappedBy="report")
    @ToString.Exclude
    @JsonIgnoreProperties({"report", "similarities"})
    private List<Block> blocks;

    @OneToMany(mappedBy="report")
    @ToString.Exclude
    @JsonIgnoreProperties({"report", "prompt"}) // "block",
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
