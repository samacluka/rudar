package com.mine.planning.config;

import lombok.Data;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.context.properties.EnableConfigurationProperties;
import org.springframework.stereotype.Component;

@Component
@Data
@EnableConfigurationProperties
public class AppProperties {

    @Value("#{'${spring.profiles.active}'.trim()}")
    private String activeProfile;

    @Value("#{'${spring.application.name}'.trim()}")
    private String appName;

    @Value("#{'${file.storage.type}'.trim()}")
    private String fileStorageType;

    @Value("#{'${file.storage.location}'.trim()}")
    private String fileStorageLocation;

    @Value("#{'${file.storage.connectionString}'.trim()}")
    private String fileStorageConnectionString;

    @Value("#{'${spring.rabbitmq.host}'.trim()}")
    private String rabbitMQHost;

    @Value("${spring.rabbitmq.port}")
    private Integer rabbitMQPort;

    @Value("#{'${spring.rabbitmq.username}'.trim()}")
    private String rabbitMQUser;

    @Value("#{'${spring.rabbitmq.password}'.trim()}")
    private String rabbitMQPassword;

    @Value("#{'${spring.rabbitmq.to.flask}'.trim()}")
    private String rabbitMQToFlask;

    @Value("#{'${spring.rabbitmq.to.spring}'.trim()}")
    private String rabbitMQToSpring;

}
