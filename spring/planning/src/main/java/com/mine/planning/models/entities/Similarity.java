package com.mine.planning.models.entities;

import com.mine.planning.utils.CryptoUtil;
import jakarta.persistence.*;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
@Entity
@Table(name="similarities")
public class Similarity {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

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
    private Report report;

    @ManyToOne
    @JoinColumn(name="block_id")
    private Block block;

    @ManyToOne
    @JoinColumn(name="prompt_id")
    private Prompt prompt;

    public void setPromptText(String promptText){
        this.promptText = promptText;
        if(promptText == null) this.hash = null;
        else this.hash = CryptoUtil.SHA256(this.promptText);
    }
}
