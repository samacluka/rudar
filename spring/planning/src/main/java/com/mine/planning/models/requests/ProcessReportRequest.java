package com.mine.planning.models.requests;

import com.fasterxml.jackson.annotation.JsonProperty;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class ProcessReportRequest {

    @JsonProperty("file_name")
    private String fileName;

    @JsonProperty("report_id")
    private Long reportId;
}
