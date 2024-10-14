package com.mine.planning.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnore;
import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.mine.planning.models.entities.base.BTRModel;
import com.mine.planning.utils.CryptoUtil;
import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.Table;
import jakarta.persistence.Transient;
import lombok.*;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
@JsonIgnoreProperties({"hibernateLazyInitializer", "handler"})
@JsonInclude(JsonInclude.Include.NON_NULL)
@Entity
@Table(name="blocks")
public class Block extends BTRModel {

    @Column(name="page_number")
    private Integer pageNumber;

    @Column(name="text")
    private String text;

    @Column(name="hash")
    private String hash;

    @JsonIgnore
    private transient double[] embedding;

    private transient Boolean hasEmbedding;

    public void setText(String text){
        this.text = text;
        if(text == null) this.hash = null;
        else this.hash = CryptoUtil.SHA256(this.text);
    }
}
