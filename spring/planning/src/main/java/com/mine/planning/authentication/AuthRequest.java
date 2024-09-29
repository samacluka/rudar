package com.mine.planning.authentication;

import lombok.Data;

@Data
public class AuthRequest {
    private String username;
    private String password;
}
