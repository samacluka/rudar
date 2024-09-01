package com.mine.planning.services.communication;

import com.mine.planning.models.messages.RabbitMessage;
import com.mine.planning.services.entities.EvaluationsService;
import com.mine.planning.utils.JSON;
import com.rabbitmq.client.Channel;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.amqp.core.Message;
import org.springframework.amqp.rabbit.listener.api.ChannelAwareMessageListener;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.Arrays;
import java.util.List;

@Service
public class RabbitMQReceiver implements ChannelAwareMessageListener {

    private static final Logger LOG = LoggerFactory.getLogger(RabbitMQReceiver.class);

    @Autowired
    private EvaluationsService evaluationsService;

    @Override
    public void onMessage(Message message, Channel channel) throws Exception {
        RabbitMessage body = JSON.parse(new String(message.getBody()), RabbitMessage.class);

        if(!validateMessageBody(body)) {
            channel.basicAck(message.getMessageProperties().getDeliveryTag(), false);
            return;
        }

        try {
            assert body != null;
            handleBusinessLogic(body);

            channel.basicAck(message.getMessageProperties().getDeliveryTag(), false);
        } catch(Exception e){
            channel.basicNack(message.getMessageProperties().getDeliveryTag(), false, true);
        }
    }

    private boolean validateMessageBody(RabbitMessage body) {
        if(body == null){
            LOG.error("Message JSON is null");
            return false;
        }

        if(body.getType() == null){
            LOG.error("Message Type is null: {}", body);
            return false;
        }

        List<Integer> messageTypes = Arrays.stream(RabbitMessage.ToSpringTypes.values()).map(RabbitMessage.ToSpringTypes::getValue).toList();
        if(!messageTypes.contains(body.getType())){
            LOG.error("Invalid Message Type: {}", body);
            return false;
        }

        if (RabbitMessage.ToSpringTypes.EVALUATE.getValue().equals(body.getType())) {
            try {
                Long.valueOf(String.valueOf(body.getPayload()));
            } catch(NumberFormatException e){
                LOG.error("Invalid Message Payload: {}", body);
                return false;
            }
        }

        return true;
    }

    private void handleBusinessLogic(RabbitMessage body){
        if (RabbitMessage.ToSpringTypes.EVALUATE.getValue().equals(body.getType())) {
            evaluationsService.evaluateExpressions(((Integer) body.getPayload()).longValue());
        }
    }

}

