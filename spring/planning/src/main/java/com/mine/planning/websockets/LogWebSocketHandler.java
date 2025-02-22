package com.mine.planning.websockets;

import com.mine.planning.services.communication.RabbitMQListener;
import lombok.Getter;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.amqp.rabbit.listener.RabbitListenerEndpointRegistry;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;
import org.springframework.web.socket.CloseStatus;
import org.springframework.web.socket.WebSocketSession;
import org.springframework.web.socket.handler.TextWebSocketHandler;

import java.io.IOException;
import java.util.List;
import java.util.concurrent.CopyOnWriteArrayList;

@Component
public class LogWebSocketHandler extends TextWebSocketHandler {

    private static final Logger LOG = LoggerFactory.getLogger(RabbitMQListener.class);

    @Getter
    private final List<WebSocketSession> sessions = new CopyOnWriteArrayList<>();

    @Autowired
    private RabbitListenerEndpointRegistry rabbitListenerEndpointRegistry;

    @Override
    public void afterConnectionEstablished(WebSocketSession session) {
        try {
            sessions.add(session);
            LOG.info("WebSocket connection established: " + session.getId());

            if (sessions.size() == 1) {  // Start the listener only when the first WebSocket session is established
                startRabbitListener();
            }
        } catch (Exception e) {
            LOG.error("Error establishing WebSocket connection", e);
            try {
                session.close(CloseStatus.SERVER_ERROR.withReason("Internal server error"));
            } catch (IOException ex) {
                LOG.error("Error closing WebSocket session", ex);
            }
        }
    }

    @Override
    public void afterConnectionClosed(WebSocketSession session, CloseStatus status) {
        try {
            sessions.remove(session);
            LOG.info("WebSocket connection closed: {}. With status {}", session.getId(), status.getReason());

            if (sessions.isEmpty()) {  // Stop the listener when no WebSocket sessions are active
                stopRabbitListener();
            }
        } catch (Exception e) {
            LOG.error("Error closing WebSocket connection", e);
            try {
                session.close(CloseStatus.SERVER_ERROR.withReason("Internal server error"));
            } catch (IOException ex) {
                LOG.error("Error closing WebSocket session", ex);
            }
        }
    }

    private void startRabbitListener() {
        rabbitListenerEndpointRegistry.getListenerContainer("logsListener").start();  // Start the listener
        LOG.info("RabbitMQ listener started");
    }

    private void stopRabbitListener() {
        rabbitListenerEndpointRegistry.getListenerContainer("logsListener").stop();  // Stop the listener
        LOG.info("RabbitMQ listener stopped");
    }
}
