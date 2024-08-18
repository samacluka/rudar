package com.mine.planning.models.entities;

import com.mine.planning.utils.CryptoUtil;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class Similarity {

    private Long id;

    private Long blockId;
    private Block block;

    private Long promptId;
    private String promptText;
    private Prompt prompt;

    private String hash;
    private Double relatedness;

    public String getHash(){
        if(this.promptText != null && (this.hash == null || this.hash.isBlank())){
            this.hash = CryptoUtil.SHA256(this.promptText);
        }
        return this.hash;
    }


}
