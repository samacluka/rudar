package com.rudar.missioncontrol.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.rudar.missioncontrol.models.entities.base.BaseModel;
import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.Table;
import lombok.*;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
@JsonIgnoreProperties({"hibernateLazyInitializer", "handler"})
@JsonInclude(JsonInclude.Include.NON_NULL)
@Entity
@Table(name="task_statuses")
public class TaskStatus extends BaseModel {

    public final static Long QUEUED = 1L;
    public final static Long EXECUTING = 2L;
    public final static Long COMPLETED = 3L;
    public final static Long CANCELLED = 4L;
    public final static Long CRITICAL_FAILURE = 5L;
    public final static Long GENERAL_FAILURE = 6L;

    @Column(name="name", nullable=false)
    private Long name;

    @Column(name="description", nullable=false)
    private Long description;

}
