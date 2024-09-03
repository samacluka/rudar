package com.mine.planning.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.mine.planning.models.entities.base.BaseModel;
import jakarta.persistence.*;
import lombok.*;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
@JsonIgnoreProperties({"hibernateLazyInitializer", "handler"})
@JsonInclude(JsonInclude.Include.NON_NULL)
@Entity
@Table(name="answers")
public class Answer extends BaseModel {

    @Column(name="report_id", nullable=false)
    private Long reportId;

    @Column(name="prompt_id", nullable=false)
    private Long promptId;

    @Column(name="prompt_text", nullable=false)
    private String promptText;

    @Column(name="answer")
    private String answer;

}
