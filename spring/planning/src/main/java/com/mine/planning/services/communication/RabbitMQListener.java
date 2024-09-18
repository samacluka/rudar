package com.mine.planning.services.communication;

import com.mine.planning.websockets.LogRelayService;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.amqp.rabbit.annotation.RabbitListener;
import org.springframework.stereotype.Service;


@Service
public class RabbitMQListener {

    private static final Logger LOG = LoggerFactory.getLogger(RabbitMQListener.class);

    private final LogRelayService logRelayService;

    public RabbitMQListener(LogRelayService logRelayService) {
        this.logRelayService = logRelayService;
    }

    @RabbitListener(queues = "logs_queue", id = "logsListener")
    public void listen(String message) {
        LOG.info("Received message from RabbitMQ: " + message);
        logRelayService.broadcastMessage(message);
    }
}
