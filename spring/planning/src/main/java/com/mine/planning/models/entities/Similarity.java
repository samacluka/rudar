package com.mine.planning.models.entities;

import com.mine.planning.utils.CryptoUtil;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.io.Serializable;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class Similarity implements Serializable {

    private Long id;

    private Long blockId;
    private Block block;

    private Long promptId;
    private Prompt prompt;
    private String promptText;
    private String hash;

    private Double relatedness;

    public String getHash(){
        if(this.hash == null || this.hash.isBlank()){
            this.computeHash();
        }
        return this.hash;
    }

    public void computeHash(){
        if(this.promptText == null) {
            this.hash = null;
            return;
        }

        this.hash = CryptoUtil.SHA256(this.promptText);
    }

}
