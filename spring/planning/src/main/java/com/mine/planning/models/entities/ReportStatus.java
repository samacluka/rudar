package com.mine.planning.models.entities;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.Getter;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class ReportStatus {
    private Long id;
    private String name;
    private String description;

    @Getter
    public enum values {
        UNPROCESSED(1L),
        PROCESSING(2L),
        PROCESSED(3L),
        FAILED(4L);

        private final Long value;

        values(Long value) {
            this.value = value;
        }

    }
}
