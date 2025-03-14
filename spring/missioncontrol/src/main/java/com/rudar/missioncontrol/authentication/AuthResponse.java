package com.rudar.missioncontrol.authentication;

import com.rudar.missioncontrol.models.entities.User;
import lombok.AllArgsConstructor;
import lombok.Data;

@Data
@AllArgsConstructor
public class AuthResponse {
    private User user;
    private String jwt;
    private long millisecondsToExpiry;
}
