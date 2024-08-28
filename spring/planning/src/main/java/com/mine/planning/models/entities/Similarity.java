package com.mine.planning.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.mine.planning.models.entities.base.BaseModel;
import com.mine.planning.utils.CryptoUtil;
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
@Table(name="similarities")
public class Similarity extends BaseModel {

    @Basic
    @Column(name="report_id", nullable=false, insertable=false, updatable=false)
    private Long reportId;

    @Basic
    @Column(name="block_id", nullable=false, insertable=false, updatable=false)
    private Long blockId;

    @Basic
    @Column(name="prompt_id", nullable=false, insertable=false, updatable=false)
    private Long promptId;

    @Column(name="prompt_text")
    private String promptText;

    @Column(name="hash", length=64)
    private String hash;

    @Column(name="relatedness", precision=16)
    private Double relatedness;

    @ManyToOne
    @JoinColumn(name="report_id")
    @JsonIgnoreProperties({"uoms", "blocks", "similarities", "answers", "reportParameters", "evaluations"})
    private Report report;

    @ManyToOne
    @JoinColumn(name="block_id")
    @ToString.Exclude
    @JsonIgnoreProperties({"report", "similarities"})
    private Block block;

    @ManyToOne
    @JoinColumn(name="prompt_id")
    @ToString.Exclude
    @JsonIgnoreProperties({"parameters", "answers"})
    private Prompt prompt;

    public void setPromptText(String promptText){
        this.promptText = promptText;
        if(promptText == null) this.hash = null;
        else this.hash = CryptoUtil.SHA256(this.promptText);
    }
}
