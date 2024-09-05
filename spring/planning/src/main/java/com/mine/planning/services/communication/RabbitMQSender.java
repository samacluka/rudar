package com.mine.planning.services.communication;

import com.mine.planning.config.AppProperties;
import com.mine.planning.models.messages.RabbitMessage;
import com.mine.planning.models.requests.RunPromptMessage;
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
        rabbitMessage.setType(RabbitMessage.ToFlaskTypes.PROCESS_REPORT);
        rabbitMessage.setPayload(reportId);
        sendToFlask(JSON.stringify(rabbitMessage));
    }

    public void generatePromptEmbeddings(List<Long> promptIds){
        if(promptIds == null || promptIds.isEmpty()) return;
        RabbitMessage rabbitMessage = new RabbitMessage();
        rabbitMessage.setType(RabbitMessage.ToFlaskTypes.GENERATE_PROMPT_EMBEDDINGS);
        rabbitMessage.setPayload(promptIds);
        sendToFlask(JSON.stringify(rabbitMessage));
    }

    public void queueRunPrompt(List<Long> promptIds, Long reportId){
        if(promptIds == null || promptIds.isEmpty() || reportId == null) return;

        RunPromptMessage runPromptMessage = new RunPromptMessage();
        runPromptMessage.setPromptIds(promptIds);
        runPromptMessage.setReportId(reportId);

        RabbitMessage rabbitMessage = new RabbitMessage();
        rabbitMessage.setType(RabbitMessage.ToFlaskTypes.RUN_PROMPT_AGAINST_REPORT);
        rabbitMessage.setPayload(runPromptMessage);

        sendToFlask(JSON.stringify(rabbitMessage));
    }

    public void queueEvaluation(Long reportId){
        if(reportId == null) return;
        RabbitMessage rabbitMessage = new RabbitMessage();
        rabbitMessage.setType(RabbitMessage.ToSpringTypes.EVALUATE);
        rabbitMessage.setPayload(reportId);
        sendToSpring(JSON.stringify(rabbitMessage));
    }

    private void sendToFlask(String message) {
        rabbitTemplate.convertAndSend(appProperties.getRabbitMQToFlask(), message);
    }

    private void sendToSpring(String message) {
        rabbitTemplate.convertAndSend(appProperties.getRabbitMQToSpring(), message);
    }
}
