package com.rudar.missioncontrol.models.requests;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class DeletePromptOutputsByReportRequest {
    private Long reportId;
    private Long promptId;
}
