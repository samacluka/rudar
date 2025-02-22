package com.mine.planning.config;

import java.util.HashMap;
import java.util.Map;

import org.springframework.amqp.core.Queue;
import org.springframework.amqp.rabbit.connection.CachingConnectionFactory;
import org.springframework.amqp.rabbit.connection.ConnectionFactory;
import org.springframework.amqp.rabbit.core.RabbitTemplate;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class RabbitMQConfig {

    @Autowired
    AppProperties appProperties;

    @Bean
    public ConnectionFactory connectionFactory() {
        CachingConnectionFactory connectionFactory = new CachingConnectionFactory(appProperties.getRabbitMQHost(), appProperties.getRabbitMQPort());
        connectionFactory.setUsername(appProperties.getRabbitMQUser());
        connectionFactory.setPassword(appProperties.getRabbitMQPassword());
        connectionFactory.setConnectionTimeout(120);
        return connectionFactory;
    }

    @Bean
    public RabbitTemplate rabbitTemplate(ConnectionFactory connectionFactory) {
        return new RabbitTemplate(connectionFactory);
    }

    @Bean
    public Queue toFlask() {
        Map<String, Object> args = new HashMap<>();
        args.put("x-message-ttl", 24 * 60 * 60 * 1000);
        return new Queue("logs_queue", true, false, false, args);
    }

}

