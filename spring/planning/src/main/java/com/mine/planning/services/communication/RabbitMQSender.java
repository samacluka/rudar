package com.mine.planning.services.communication;

import com.mine.planning.models.messages.RabbitMessage;
import com.mine.planning.models.requests.GeneratePromptEmbeddingsRequest;
import com.mine.planning.models.responses.SuccessResponse;
import com.mine.planning.utils.JSON;
import org.springframework.amqp.rabbit.core.RabbitTemplate;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class RabbitMQSender {

    private static final String QUEUE_TO_FLASK = "to_flask";

    @Autowired
    RabbitTemplate rabbitTemplate;

    public void processReport(Long reportId){
        if(reportId == null) return;
        RabbitMessage rabbitMessage = new RabbitMessage();
        rabbitMessage.setType(RabbitMessage.MessageTypes.PROCESS_REPORT.getValue());
        rabbitMessage.setPayload(reportId);
        sendToFlask(JSON.stringify(rabbitMessage));
    }

    public void generatePromptEmbeddings(List<Long> ids){
        if(ids == null || ids.isEmpty()) return;
        RabbitMessage rabbitMessage = new RabbitMessage();
        rabbitMessage.setType(RabbitMessage.MessageTypes.PROCESS_REPORT.getValue());
        rabbitMessage.setPayload(ids);
        sendToFlask(JSON.stringify(rabbitMessage));
    }

    private void sendToFlask(String message) {
        rabbitTemplate.convertAndSend(QUEUE_TO_FLASK, message);
    }
}
