package com.mine.planning.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnore;
import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.mine.planning.models.entities.base.BaseModel;
import com.mine.planning.utils.CryptoUtil;
import jakarta.persistence.*;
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
@Table(name="blocks")
public class Block extends BaseModel {

    @Basic
    @Column(name="report_id", nullable=false, insertable=false, updatable=false)
    private Long reportId;

    @Column(name="page_number")
    private Integer pageNumber;

    @Column(name="text")
    private String text;

    @Column(name="hash")
    private String hash;

    @Transient
    @JsonIgnore
    private double[] embedding;

    @ManyToOne
    @JoinColumn(name="report_id")
    private Report report;

    @OneToMany(mappedBy="block")
    @ToString.Exclude
    @JsonIgnoreProperties({"report", "block", "prompt"})
    private List<Similarity> similarities;

    public void setText(String text){
        this.text = text;
        if(text == null) this.hash = null;
        else this.hash = CryptoUtil.SHA256(this.text);
    }
}
