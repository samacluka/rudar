package com.rudar.missioncontrol.config;

import org.springframework.amqp.core.*;
import org.springframework.amqp.rabbit.connection.CachingConnectionFactory;
import org.springframework.amqp.rabbit.connection.ConnectionFactory;
import org.springframework.amqp.rabbit.core.RabbitAdmin;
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
    public DirectExchange logsExchange() {
        return new DirectExchange("logs", true, false);
    }

    @Bean
    public RabbitAdmin rabbitAdmin(ConnectionFactory connectionFactory) {
        return new RabbitAdmin(connectionFactory);
    }

    @Bean
    public Queue step1Queue() {
        return new Queue("step_1_report_dissection", true);
    }

    @Bean
    public Queue step2Queue() {
        return new Queue("step_2_embedding_generation", true);
    }

    @Bean
    public Queue step3Queue() {
        return new Queue("step_3_answers_extraction", true);
    }

    @Bean
    public Queue step4Queue() {
        return new Queue("step_4_expression_evaluation", true);
    }

}

