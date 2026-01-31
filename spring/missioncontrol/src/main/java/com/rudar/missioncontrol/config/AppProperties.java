package com.rudar.missioncontrol.config;

import jakarta.annotation.PostConstruct;
import lombok.AccessLevel;
import lombok.Data;
import lombok.Getter;
import lombok.Setter;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.context.properties.EnableConfigurationProperties;
import org.springframework.core.env.Environment;
import org.springframework.stereotype.Component;

import java.util.Arrays;
import java.util.List;
import java.util.Optional;

@Component
@Data
@EnableConfigurationProperties
public class AppProperties {

    private static final Logger LOG = LoggerFactory.getLogger(AppProperties.class);

    @Getter(AccessLevel.NONE)
    @Setter(AccessLevel.NONE)
    private final Environment environment;

    @Value("#{'${app.domain}'.trim()}")
    private String domain;

    @Value("#{'${app.subdomain.missioncontrol}'.trim()}")
    private String mcSubDomain;

    @Value("#{'${app.subdomain.superset}'.trim()}")
    private String superSetSubDomain;

    @Value("#{'${app.subdomain.rabbitmq}'.trim()}")
    private String rabbitMqSubDomain;

    @Value("#{'${app.port.backend}'.trim()}")
    private String backendPort;

    @Value("#{'${app.port.superset}'.trim()}")
    private String superSetPort;

    @Value("#{'${spring.auth.secretkey}'.trim()}")
    private String secretKey;

    @Value("#{'${api.security.key}'.trim()}")
    private String apiKey;

    @Value("#{'${lucene.index.path:lucene-index}'.trim()}")
    private String luceneIndexPath;

    @Value("#{'${spring.application.name}'.trim()}")
    private String appName;

    @Value("#{'${file.storage.location}'.trim()}")
    private String fileStorageLocation;

    @Value("#{'${spring.rabbitmq.host}'.trim()}")
    private String rabbitMQHost;

    @Value("${spring.rabbitmq.port}")
    private Integer rabbitMQPort;

    @Value("${spring.rabbitmq.management.port}")
    private Integer rabbitMQManagementPort;

    @Value("#{'${spring.rabbitmq.username}'.trim()}")
    private String rabbitMQUser;

    @Value("#{'${spring.rabbitmq.password}'.trim()}")
    private String rabbitMQPassword;

    private List<String> targetDatabases;

    @PostConstruct
    private void init() {
        this.targetDatabases = Arrays.stream(
            Optional.ofNullable(environment.getProperty("cron.copy.database.targets")).orElse("").split(",")
        ).filter(t -> !t.isBlank()).map(String::trim).toList();

        if(this.apiKey != null && this.apiKey.length() < 50){
            LOG.error("!!! SPRING API KEY Must be at least 50 characters !!!");
            System.exit(1);
        }
    }

}
