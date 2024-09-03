package com.mine.planning.models.messages;

import lombok.Data;

@Data
public class RabbitMessage {
    private Integer type;
    private Object payload;

    public static class ToFlaskTypes {
        public static Integer PROCESS_REPORT = 1;
        public static Integer GENERATE_PROMPT_EMBEDDINGS = 2;
        public static Integer RUN_PROMPT_AGAINST_REPORT = 3;
    }

    public static class ToSpringTypes {
        public static Integer EVALUATE = 1;
    }
}
