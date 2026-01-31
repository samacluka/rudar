package com.rudar.missioncontrol.models.responses;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class SystemSettings {
    private Boolean isDiskEnabled;

    private String domain;

    private String missionControlSubDomain;
    private String superSetSubDomain;
    private String rabbitMQSubDomain;

    private String missionControlPort;
    private String superSetPort;
    private String rabbitMQPort;
}
