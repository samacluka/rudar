package com.rudar.missioncontrol.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.rudar.missioncontrol.models.entities.base.BTRModel;
import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.Table;
import lombok.*;

import java.time.LocalDateTime;
import java.util.Map;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
@JsonIgnoreProperties({"hibernateLazyInitializer", "handler"})
@JsonInclude(JsonInclude.Include.NON_NULL)
@Entity
@Table(name="tasks")
public class Task extends BTRModel {

    @Column(name = "cancelled_at")
    private LocalDateTime cancelledAt;

    @Column(name="batch_id", nullable=false)
    private Long batchId;

    @Column(name="report_id", nullable=false)
    private Long reportId;

    @Column(name="last_completed_step_id")
    private Long lastCompletedStepId;

    @Column(name="task_status_id", nullable=false)
    private Long taskStatusId;

    @Column(name="reviewed")
    private Boolean reviewed;

    @Column(name="error_notes")
    private String errorNotes;

    @Column(name="processing_milliseconds")
    private Integer processingMilliseconds;

    @Column(name="processing_cost")
    private Double processingCost;

    private transient Map<String, Object> properties;

}
