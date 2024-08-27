package com.mine.planning.models.responses;

import lombok.*;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class ProcessReportResponse {
    private Boolean successful;
    private String errorMessage;
    private Double processingCost;
}
