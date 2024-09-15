package com.mine.planning.websockets;


import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;
import org.springframework.web.socket.TextMessage;
import org.springframework.web.socket.WebSocketSession;

import java.io.IOException;
import java.util.List;

@Service
public class LogRelayService {

    private static final Logger LOG = LoggerFactory.getLogger(LogRelayService.class);

    private final LogWebSocketHandler logWebSocketHandler;

    public LogRelayService(LogWebSocketHandler logWebSocketHandler) {
        this.logWebSocketHandler = logWebSocketHandler;
    }

    public void broadcastMessage(String message) {
        List<WebSocketSession> sessions = logWebSocketHandler.getSessions();

        for (WebSocketSession session : sessions) {
            try {
                LOG.info("Sending message to WebSocket client: " + session.getId());
                session.sendMessage(new TextMessage(message));
            } catch (IOException e) {
                LOG.error(e.getMessage());
            }
        }
    }
}
