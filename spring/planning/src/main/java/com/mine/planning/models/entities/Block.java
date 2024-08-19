package com.mine.planning.models.entities;

import com.mine.planning.utils.CryptoUtil;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class Block {

    private Long id;
    private Integer pageNum;
    private String text;
    private String hash;
    private double[] embedding;

    private Report report;
    private List<Similarity> similarities;

    public String getHash(){
        if(this.text != null && (this.hash == null || this.hash.isBlank())){
            this.hash = CryptoUtil.SHA256(this.text);
        }
        return this.hash;
    }
}
