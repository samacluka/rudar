package com.rudar.missioncontrol.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.rudar.missioncontrol.models.entities.base.BaseModel;
import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.Table;
import jakarta.persistence.Transient;
import lombok.*;

import java.time.LocalDateTime;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
@JsonIgnoreProperties({"hibernateLazyInitializer", "handler"})
@JsonInclude(JsonInclude.Include.NON_NULL)
@Entity
@Table(name="batches")
public class Batch extends BaseModel {

    @Column(name = "cancelled_at")
    private LocalDateTime cancelledAt;

    @Column(name="name", nullable=false)
    private String name;

    @Column(name="request_json", nullable=false)
    private String requestJson;

    @Column(name="start_step_id", nullable=false)
    private Integer startStepId;

    @Column(name="end_step_id", nullable=false)
    private Integer endStepId;

    @Transient
    private String workerName;

}
