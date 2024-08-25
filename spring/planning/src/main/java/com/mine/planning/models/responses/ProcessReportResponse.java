package com.mine.planning.models.responses;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class ProcessReportResponse {
    private Boolean successful;
    private String errorMessage;
    private Double processingCost;
}
