package com.mine.planning.models.entities;

import com.mine.planning.utils.CryptoUtil;
import jakarta.persistence.*;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@NoArgsConstructor
@AllArgsConstructor
@Entity
@Table(name="blocks")
public class Block {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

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
    private double[] embedding;

    @ManyToOne
    @JoinColumn(name="report_id")
    private Report report;

    @OneToMany(mappedBy="block")
    private List<Similarity> similarities;

    public void setText(String text){
        this.text = text;
        if(text == null) this.hash = null;
        else this.hash = CryptoUtil.SHA256(this.text);
    }
}
