package com.mine.planning.models.messages;

import lombok.Data;
import lombok.Getter;

@Data
public class RabbitMessage {
    private Integer type;
    private Object payload;

    @Getter
    public enum MessageTypes {
        PROCESS_REPORT(1),
        GENERATE_PROMPT_EMBEDDINGS(2);

        private final Integer value;

        MessageTypes(Integer value) {
            this.value = value;
        }
    }
}
