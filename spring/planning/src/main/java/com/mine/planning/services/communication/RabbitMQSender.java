package com.mine.planning.services.communication;

import com.mine.planning.config.AppProperties;
import com.mine.planning.utils.JSON;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.amqp.core.Message;
import org.springframework.amqp.core.MessageDeliveryMode;
import org.springframework.amqp.core.MessageProperties;
import org.springframework.amqp.rabbit.core.RabbitTemplate;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.*;

@Service
public class RabbitMQSender {

    private static final Logger LOG = LoggerFactory.getLogger(RabbitMQSender.class);

    @Autowired
    RabbitTemplate rabbitTemplate;

    @Autowired
    AppProperties appProperties;

    public void processReport(Long reportId) {
        if (reportId == null) return;

        try {
            String taskId = UUID.randomUUID().toString();

            Map<String, Object> headers = new HashMap<>();
            headers.put("lang", "py");
            headers.put("task", "process_report");
            headers.put("id", taskId);

            MessageProperties messageProperties = new MessageProperties();
            messageProperties.setCorrelationId(taskId);
            messageProperties.setContentType(MessageProperties.CONTENT_TYPE_JSON);
            messageProperties.setContentEncoding("utf-8");
            messageProperties.setDeliveryMode(MessageDeliveryMode.PERSISTENT);
            messageProperties.setHeaders(headers);

            Map<String, Object> messageBody = new HashMap<>();
            messageBody.put("args", new Object[]{reportId});
            messageBody.put("kwargs", new HashMap<>());

            String messageBodyJson = JSON.stringify(messageBody);
            if(messageBodyJson == null) throw new RuntimeException("Unable to serialize rabbit message");
            Message message = new Message(messageBodyJson.getBytes(), messageProperties);

            rabbitTemplate.convertAndSend(appProperties.getRabbitMQToFlask(), message);
        } catch (Exception e) {
            LOG.error("Failed to send message", e);
        }
    }
}
