package com.mine.planning.services.communication;

import com.mine.planning.config.AppProperties;
import com.mine.planning.models.messages.RabbitMessage;
import com.mine.planning.utils.JSON;
import org.springframework.amqp.rabbit.core.RabbitTemplate;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class RabbitMQSender {

    @Autowired
    RabbitTemplate rabbitTemplate;

    @Autowired
    AppProperties appProperties;

    public void processReport(Long reportId){
        if(reportId == null) return;
        RabbitMessage rabbitMessage = new RabbitMessage();
        rabbitMessage.setType(RabbitMessage.ToFlaskTypes.PROCESS_REPORT.getValue());
        rabbitMessage.setPayload(reportId);
        sendToFlask(JSON.stringify(rabbitMessage));
    }

    public void generatePromptEmbeddings(List<Long> ids){
        if(ids == null || ids.isEmpty()) return;
        RabbitMessage rabbitMessage = new RabbitMessage();
        rabbitMessage.setType(RabbitMessage.ToFlaskTypes.PROCESS_REPORT.getValue());
        rabbitMessage.setPayload(ids);
        sendToFlask(JSON.stringify(rabbitMessage));
    }

    public void queueEvaluation(Long id){
        if(id == null) return;
        RabbitMessage rabbitMessage = new RabbitMessage();
        rabbitMessage.setType(RabbitMessage.ToSpringTypes.EVALUATE.getValue());
        rabbitMessage.setPayload(id);
        sendToSpring(JSON.stringify(rabbitMessage));
    }

    private void sendToFlask(String message) {
        rabbitTemplate.convertAndSend(appProperties.getRabbitMQToFlask(), message);
    }

    private void sendToSpring(String message) {
        rabbitTemplate.convertAndSend(appProperties.getRabbitMQToSpring(), message);
    }
}
