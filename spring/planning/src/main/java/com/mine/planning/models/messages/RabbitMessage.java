package com.mine.planning.models.messages;

import lombok.Data;
import lombok.Getter;

@Data
public class RabbitMessage {
    private Integer type;
    private Object payload;

    @Getter
    public enum ToFlaskTypes {
        PROCESS_REPORT(1),
        GENERATE_PROMPT_EMBEDDINGS(2);

        private final Integer value;

        ToFlaskTypes(Integer value) {
            this.value = value;
        }
    }

    @Getter
    public enum ToSpringTypes {
        EVALUATE(1);

        private final Integer value;

        ToSpringTypes(Integer value) {
            this.value = value;
        }
    }
}
