package com.mine.planning.config;

import com.mine.planning.services.communication.RabbitMQReceiver;
import org.springframework.amqp.core.AcknowledgeMode;
import org.springframework.amqp.core.Queue;
import org.springframework.amqp.rabbit.connection.CachingConnectionFactory;
import org.springframework.amqp.rabbit.core.RabbitTemplate;
import org.springframework.amqp.rabbit.connection.ConnectionFactory;
import org.springframework.amqp.rabbit.listener.SimpleMessageListenerContainer;
import org.springframework.amqp.rabbit.listener.adapter.MessageListenerAdapter;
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
        return new Queue(appProperties.getRabbitMQToFlask(), true);
    }

    @Bean
    public Queue toSpring() {
        return new Queue(appProperties.getRabbitMQToSpring(), true);
    }

    @Bean
    public SimpleMessageListenerContainer messageListenerContainer(ConnectionFactory connectionFactory,
                                                                   MessageListenerAdapter messageListenerAdapter) {
        SimpleMessageListenerContainer container = new SimpleMessageListenerContainer();
        container.setConnectionFactory(connectionFactory);
        container.setQueueNames(appProperties.getRabbitMQToSpring());
        container.setMessageListener(messageListenerAdapter);
        container.setAcknowledgeMode(AcknowledgeMode.MANUAL);
        return container;
    }

    @Bean
    public MessageListenerAdapter messageListenerAdapter(RabbitMQReceiver listener) {
        return new MessageListenerAdapter(listener, "callback");
    }
}

