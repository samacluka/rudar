package com.mine.planning.models.entities;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class Answer {

    private Long id;
    private Long promptId;
    private String promptText;
    private String answer;

    private Prompt prompt;

}
