package com.mine.planning.models.entities;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class DataType {
    private Long id;
    private String name;
    private String abbreviation;
    private String description;

    public enum values {
        STRING(1L),
        DATE(2L),
        NUMBER(3L),
        BOOLEAN(4L);

        private final Long value;

        values(Long value) {
            this.value = value;
        }

        public Long getValue() {
            return value;
        }
    }
}
