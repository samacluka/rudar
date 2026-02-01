package com.rudar.missioncontrol.models.responses;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class SystemSettings {
    private Boolean isDiskEnabled;

    private String rabbitmqUrl;
    private String supersetUrl;
}
