package com.rudar.missioncontrol.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.rudar.missioncontrol.models.entities.base.BaseModel;
import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.Table;
import lombok.*;

import java.util.HashMap;
import java.util.Map;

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
    public final static Long ANSWERS_EXTRACTION = 3L;
    public final static Long EXPRESSION_EVALUATION = 4L;

    public static final Map<Long, String> STEP_QUEUE_MAP = new HashMap<>();
    public static final Map<Long, String> STEP_TASK_MAP = new HashMap<>();

    static {
        STEP_QUEUE_MAP.put(REPORT_DISSECTION, "step_1_report_dissection");
        STEP_QUEUE_MAP.put(EMBEDDING_GENERATION, "step_2_embedding_generation");
        STEP_QUEUE_MAP.put(ANSWERS_EXTRACTION, "step_3_answers_extraction");
        STEP_QUEUE_MAP.put(EXPRESSION_EVALUATION, "step_4_expression_evaluation");

        STEP_TASK_MAP.put(REPORT_DISSECTION, "process_step_1_report_dissection");
        STEP_TASK_MAP.put(EMBEDDING_GENERATION, "process_step_2_embedding_generation");
        STEP_TASK_MAP.put(ANSWERS_EXTRACTION, "process_step_3_answers_extraction");
        STEP_TASK_MAP.put(EXPRESSION_EVALUATION, "process_step_4_expression_evaluation");
    }

    @Column(name="name", nullable=false)
    private String name;

    @Column(name="icon_name", nullable=false)
    private String iconName;

    @Column(name="order_number")
    private Integer orderNumber;


    public static String getQueueName(Number stepId) {
        return STEP_QUEUE_MAP.get(stepId.longValue());
    }

    public static String getTaskName(Number stepId) {
        return STEP_TASK_MAP.get(stepId.longValue());
    }

}
