package com.rudar.missioncontrol.websockets;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.amqp.core.*;
import org.springframework.amqp.rabbit.core.RabbitAdmin;
import org.springframework.amqp.rabbit.listener.SimpleMessageListenerContainer;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.lang.NonNull;
import org.springframework.stereotype.Component;
import org.springframework.web.socket.CloseStatus;
import org.springframework.web.socket.TextMessage;
import org.springframework.web.socket.WebSocketSession;
import org.springframework.web.socket.handler.TextWebSocketHandler;

import java.io.IOException;
import java.net.URI;
import java.util.Map;
import java.util.HashMap;
import java.util.concurrent.ConcurrentHashMap;

@Component
public class LogWebSocketHandler extends TextWebSocketHandler {

    private static final Logger LOG = LoggerFactory.getLogger(LogWebSocketHandler.class);

    private final Map<String, SimpleMessageListenerContainer> listeners = new ConcurrentHashMap<>();

    @Autowired
    private RabbitAdmin rabbitAdmin;

    @Autowired
    private DirectExchange logsExchange;

    @Override
    public void afterConnectionEstablished(@NonNull WebSocketSession session) throws Exception {
        LOG.info("WebSocket connection established: " + session.getId());

        String batchId = extractBatchIdFromUri(session.getUri());
        if (batchId == null || batchId.isEmpty()) {
            LOG.error("No batchId provided in WebSocket request URI during establishment");
            session.close(CloseStatus.BAD_DATA);
            return;
        }

        Queue queue = createNewQueue(batchId);
        startRabbitListener(queue, session);
    }

    @Override
    public void afterConnectionClosed(@NonNull WebSocketSession session, @NonNull CloseStatus status) {
        LOG.info("WebSocket connection closed: {}. With status {}", session.getId(), status.getReason());
        unsubscribeFromQueue(session.getId());
    }

    @Override
    public void handleTransportError(@NonNull WebSocketSession session, @NonNull Throwable exception) {
        LOG.error("WebSocket transport error: " + session.getId(), exception);

        if (!session.isOpen()) {
            afterConnectionClosed(session, CloseStatus.SERVER_ERROR);
        }
    }

    /****************************************************
     ******************** RABBIT LISTEN *****************
     ****************************************************/

    private void startRabbitListener(Queue queue, WebSocketSession session) {
        if (listeners.containsKey(session.getId())) {
            LOG.info("Listener already exists for session: " + session.getId());
            return; // Prevent multiple listeners for the same session
        }

        SimpleMessageListenerContainer container = new SimpleMessageListenerContainer(rabbitAdmin.getRabbitTemplate().getConnectionFactory());
        container.setQueues(queue);
        container.setMessageListener((MessageListener) message -> {
            String logMessage = new String(message.getBody());
            try {
                if (session.isOpen()) {
                    session.sendMessage(new TextMessage(logMessage));
                } else {
                    LOG.warn("WebSocket session is closed. Stopping RabbitMQ listener for session: " + session.getId());
                    unsubscribeFromQueue(session.getId());
                }
            } catch (IOException e) {
                LOG.error("Error sending message to WebSocket session: " + session.getId(), e);
                unsubscribeFromQueue(session.getId());
            }
        });
        container.start();
        listeners.put(session.getId(), container);
        LOG.info("RabbitMQ listener started for session: " + session.getId() + " on queue: " + queue.getName());
    }

    /****************************************************
     ********************** WS HELPER *******************
     ****************************************************/

    private String extractBatchIdFromUri(URI uri) {
        if (uri == null || uri.getQuery() == null) {
            return null;
        }
        String query = uri.getQuery();
        String[] params = query.split("&");
        for (String param : params) {
            if (param.startsWith("batchId=")) {
                return param.substring("batchId=".length());
            }
        }
        return null;
    }

    /****************************************************
     ******************* QUEUE CREATION *****************
     ****************************************************/

    private Queue createNewQueue(String batchId) {
        Map<String, Object> args = new HashMap<>();
        args.put("x-message-ttl", 24 * 60 * 60 * 1000); // Set expiration for the queue

        Queue queue = new AnonymousQueue(args);
        declareQueue(queue);
        bindQueueToExchange(queue, batchId);

        return queue;
    }

    private void declareQueue(Queue queue) {
        try {
            rabbitAdmin.declareQueue(queue);
            LOG.info("Queue declared: " + queue.getName());
        } catch (Exception e) {
            LOG.error("Failed to declare queue: " + queue.getName(), e);
            throw new RuntimeException("Failed to declare queue", e);
        }
    }

    private void bindQueueToExchange(Queue queue, String batchId) {
        try {
            Binding binding = BindingBuilder.bind(queue).to(logsExchange).with(String.format("B%s", batchId));
            rabbitAdmin.declareBinding(binding);
            LOG.info("Queue bound to exchange: " + queue.getName() + " with routing key: " + batchId);
        } catch (Exception e) {
            LOG.error("Failed to bind queue to exchange: " + queue.getName(), e);
            throw new RuntimeException("Failed to bind queue to exchange", e);
        }
    }

    /****************************************************
     ******************* QUEUE DELETION *****************
     ****************************************************/

    private void unsubscribeFromQueue(String sessionId) {
        SimpleMessageListenerContainer container = listeners.remove(sessionId);
        if (container != null) {
            container.stop();
            LOG.info("Unsubscribed and stopped listener for session: " + sessionId);
        }
    }
}
