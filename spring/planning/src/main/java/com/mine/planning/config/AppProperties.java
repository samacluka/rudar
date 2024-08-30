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

    @Value("#{'${flask.host}'.trim()}")
    private String flaskHost;

    @Value("#{'${flask.port}'.trim()}")
    private String flaskPort;

    @Value("#{'${file.storage.type}'.trim()}")
    private String fileStorageType;

    @Value("#{'${file.storage.directory}'.trim()}")
    private String fileStorageDirectory;

    @Value("#{'${file.storage.connectionString}'.trim()}")
    private String fileStorageConnectionString;

    @Value("#{'${file.storage.containerName}'.trim()}")
    private String fileStorageContainerName;

    @Value("#{'${spring.rabbitmq.host}'.trim()}")
    private String rabbitMQHost;

    @Value("${spring.rabbitmq.port}")
    private Integer rabbitMQPort;

    @Value("#{'${spring.rabbitmq.username}'.trim()}")
    private String rabbitMQUser;

    @Value("#{'${spring.rabbitmq.password}'.trim()}")
    private String rabbitMQPassword;

}
