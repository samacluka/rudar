package com.rudar.missioncontrol.authentication;

import lombok.Data;

@Data
public class AuthRequest {
    private String username;
    private String password;
}
