package com.rudar.missioncontrol.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.rudar.missioncontrol.models.entities.base.BaseModel;
import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.Table;
import lombok.*;

import java.util.List;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
@JsonIgnoreProperties({"hibernateLazyInitializer", "handler"})
@JsonInclude(JsonInclude.Include.NON_NULL)
@Entity
@Table(name="prompts")
public class Prompt extends BaseModel {

    @Column(name="name")
    private String name;

    @Column(name="prompt_group_id")
    private Long promptGroupId;

    @Column(name="text")
    private String text;

    @Column(name="order_number", nullable=false)
    private Integer orderNumber;

    @ToString.Exclude
    private transient List<Long> parameterIds;

    @ToString.Exclude
    private transient List<Long> chainedPromptIds;

    private transient Boolean updatable;

    public void setParameters(List<Parameter> parameters) {
        this.parameterIds = parameters.stream().map(BaseModel::getId).toList();
    }

}
