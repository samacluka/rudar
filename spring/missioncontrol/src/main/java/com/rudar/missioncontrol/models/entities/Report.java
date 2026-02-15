package com.rudar.missioncontrol.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnore;
import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.rudar.missioncontrol.models.entities.base.BaseModel;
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

    @JsonIgnore
    @Column(name="path", nullable=false, unique=true, updatable=false, length=300)
    private String path;

    @Column(name="name", nullable=false, unique=true, updatable=false, length=100)
    private String name;

    @Column(name="notes", length=1000)
    private String notes;

    @Column(name="has_blocks", nullable=false, insertable=false, updatable=false)
    private Boolean hasBlocks;

    @Column(name="has_embeddings", nullable=false, insertable=false, updatable=false)
    private Boolean hasEmbeddings;

    @Transient
    @ToString.Exclude
    @JsonIgnoreProperties({"report", "similarities"})
    private List<Block> blocks;

    @Transient
    @ToString.Exclude
    @JsonIgnoreProperties({"report", "prompt"}) // "block",
    private List<Similarity> similarities;

    @Transient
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
    public void setReportParametersMap(List<ReportParameter> reportParameters){
        this.reportParameters = reportParameters.stream()
                .filter(rp -> rp.getParameterId() != null)
                .collect(Collectors.toMap(
                        ReportParameter::getParameterId,
                        Function.identity(),
                        (oldValue, newValue) -> newValue));
    }

    @JsonIgnore
    public void setEvaluationsMap(List<Evaluation> evaluations){
        this.evaluations = evaluations.stream()
                .filter(e -> e.getExpressionId() != null)
                .collect(Collectors.toMap(
                        Evaluation::getExpressionId,
                        Function.identity(),
                        (oldValue, newValue) -> newValue));
    }

}
