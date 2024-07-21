package com.mine.planning.models.requests;

import com.fasterxml.jackson.annotation.JsonProperty;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class GeneratePromptEmbeddingsRequest {
    @JsonProperty("prompt_ids")
    private List<Long> promptIds;
}
