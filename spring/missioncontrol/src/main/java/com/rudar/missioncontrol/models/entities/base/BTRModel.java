package com.rudar.missioncontrol.models.entities.base;

import com.fasterxml.jackson.annotation.JsonIgnore;
import com.rudar.missioncontrol.models.entities.Report;
import jakarta.persistence.Column;
import jakarta.persistence.MappedSuperclass;
import jakarta.persistence.Transient;
import lombok.Getter;
import lombok.Setter;
import lombok.ToString;

@Getter
@Setter
@MappedSuperclass
public abstract class BTRModel extends BaseModel {

    @Column(name="report_id", nullable=false)
    private Long reportId;

    @Transient
    @ToString.Exclude
    @JsonIgnore
    private Report report;

}
