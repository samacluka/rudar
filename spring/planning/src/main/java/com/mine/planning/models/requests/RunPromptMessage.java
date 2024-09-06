package com.mine.planning.models.requests;

import lombok.*;

import java.util.List;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
public class RunPromptMessage {

    @ToString.Exclude
    Long reportId;

    @ToString.Exclude
    List<Long> promptIds;

}
