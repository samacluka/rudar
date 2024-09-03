package com.mine.planning.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnore;
import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.mine.planning.models.entities.base.BaseModel;
import jakarta.persistence.*;
import lombok.*;

import java.util.List;
import java.util.Map;
import java.util.function.Function;
import java.util.stream.Collectors;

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

    @ToString.Exclude
    @JsonIgnoreProperties({"report", "similarities"})
    private transient List<Block> blocks;

    @ToString.Exclude
    @JsonIgnoreProperties({"report", "prompt"}) // "block",
    private transient List<Similarity> similarities;

    @ToString.Exclude
    @JsonIgnoreProperties({"report", "prompt"})
    private transient List<Answer> answers;

    @ToString.Exclude
    @JsonIgnoreProperties({"report", "parameter", "dataType", "uom"})
    private transient Map<Long, ReportParameter> reportParameters;

    @ToString.Exclude
    @JsonIgnoreProperties({"report", "expression", "uom"})
    private transient Map<Long, Evaluation> evaluations;

    @ToString.Exclude
    @JsonIgnore
    private transient byte[] content;

    public void setReportParameters(List<ReportParameter> reportParameters){
        this.reportParameters = reportParameters.stream()
                .filter(rp -> rp.getParameterId() != null)
                .collect(Collectors.toMap(
                        ReportParameter::getParameterId,
                        Function.identity(),
                        (oldValue, newValue) -> newValue));
    }

    public void setEvaluations(List<Evaluation> evaluations){
        this.evaluations = evaluations.stream()
                .filter(e -> e.getExpressionId() != null)
                .collect(Collectors.toMap(
                        Evaluation::getExpressionId,
                        Function.identity(),
                        (oldValue, newValue) -> newValue));
    }

}
