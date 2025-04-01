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
@Table(name="steps")
public class Step extends BaseModel {

    public final static Long REPORT_DISSECTION = 1L;
    public final static Long EMBEDDING_GENERATION = 2L;
    public final static Long SIMILARITIES_COMPARISON = 3L;
    public final static Long ANSWERS_EXTRACTION = 4L;
    public final static Long EXPRESSION_EVALUATION = 5L;

    @Column(name="name", nullable=false)
    private String name;

    @Column(name="icon_name", nullable=false)
    private String iconName;

    @Column(name="order_number")
    private Integer orderNumber;

}
