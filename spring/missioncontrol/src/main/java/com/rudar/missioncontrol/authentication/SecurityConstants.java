package com.rudar.missioncontrol.authentication;

public class SecurityConstants {
    public static final String[] PUBLIC_PATHS = {
            "/api/auth/login",
            "/ws/**",
            "/actuator/health"
    };

    public static final String[] PRIVATE_IP_PREFIXES = {
            "10.",
            "172.16.",
            "192.168."
    };
}
