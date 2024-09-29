package com.mine.planning.authentication;

import com.mine.planning.models.entities.User;
import lombok.AllArgsConstructor;
import lombok.Data;

@Data
@AllArgsConstructor
public class AuthResponse {
    private User user;
    private String jwt;
    private long millisecondsToExpiry;
}
