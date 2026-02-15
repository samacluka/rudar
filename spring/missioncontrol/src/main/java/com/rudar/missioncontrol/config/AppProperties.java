package com.rudar.missioncontrol.config;

import jakarta.annotation.PostConstruct;
import lombok.Data;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.context.properties.EnableConfigurationProperties;
import org.springframework.stereotype.Component;

@Component
@Data
@EnableConfigurationProperties
public class AppProperties {

    private static final Logger LOG = LoggerFactory.getLogger(AppProperties.class);

    @Value("#{'${spring.auth.secretkey}'.trim()}")
    private String secretKey;

    @Value("#{'${api.security.key}'.trim()}")
    private String apiKey;

    @Value("#{'${lucene.index.path}'.trim()}")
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

    @Value("#{'${app.rabbitmq.management.url}'.trim()}")
    private String rabbitmqUrl;

    @Value("#{'${app.apache.superset.url}'.trim()}")
    private String supersetUrl;

    @Value("#{'${spring.database}'.trim()}")
    private String springDatabase;

    @Value("#{'${superset.database}'.trim()}")
    private String supersetDatabase;

    @PostConstruct
    private void init() {
        if(this.apiKey != null && this.apiKey.length() < 50){
            LOG.error("!!! SPRING API KEY Must be at least 50 characters !!!");
            System.exit(1);
        }
    }

}
