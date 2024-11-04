package com.mine.planning.config;

import jakarta.annotation.PostConstruct;
import lombok.AccessLevel;
import lombok.Data;
import lombok.Getter;
import lombok.Setter;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.context.properties.EnableConfigurationProperties;
import org.springframework.core.env.Environment;
import org.springframework.stereotype.Component;

import java.util.Arrays;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Optional;

@Component
@Data
@EnableConfigurationProperties
public class AppProperties {

    @Getter(AccessLevel.NONE)
    @Setter(AccessLevel.NONE)
    private final Environment environment;

    @Value("#{'${spring.profiles.active}'.trim()}")
    private String activeProfile;

    @Value("#{'${spring.auth.secretkey}'.trim()}")
    private String secretKey;

    @Value("#{'${spring.application.name}'.trim()}")
    private String appName;

    @Value("#{'${file.storage.location}'.trim()}")
    private String fileStorageLocation;

    @Value("#{'${spring.rabbitmq.host}'.trim()}")
    private String rabbitMQHost;

    @Value("${spring.rabbitmq.port}")
    private Integer rabbitMQPort;

    @Value("#{'${spring.rabbitmq.username}'.trim()}")
    private String rabbitMQUser;

    @Value("#{'${spring.rabbitmq.password}'.trim()}")
    private String rabbitMQPassword;

    private Map<Integer, Boolean> allowedSteps;

    private List<String> targetDatabases;

    @PostConstruct
    private void init() {
        allowedSteps = new HashMap<>();
        allowedSteps.put(1, Boolean.parseBoolean(environment.getProperty("steps.allowed.one", "false")));
        allowedSteps.put(2, Boolean.parseBoolean(environment.getProperty("steps.allowed.two", "false")));
        allowedSteps.put(3, Boolean.parseBoolean(environment.getProperty("steps.allowed.three", "false")));
        allowedSteps.put(4, Boolean.parseBoolean(environment.getProperty("steps.allowed.four", "false")));
        allowedSteps.put(5, Boolean.parseBoolean(environment.getProperty("steps.allowed.five", "false")));

        this.targetDatabases = Arrays.stream(
            Optional.ofNullable(environment.getProperty("cron.copy.database.targets")).orElse("").split(",")
        ).filter(t -> !t.isBlank()).toList();
    }

}
