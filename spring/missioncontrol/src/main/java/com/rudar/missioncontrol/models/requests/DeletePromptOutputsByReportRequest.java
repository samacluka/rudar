package com.rudar.missioncontrol.models.requests;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class DeletePromptOutputsByReportRequest {
    private Long reportId;
        private List<Long> promptIds;
}
