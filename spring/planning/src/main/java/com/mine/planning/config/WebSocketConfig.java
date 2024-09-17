package com.mine.planning.config;

import com.mine.planning.authentication.WsHandshakeInterceptor;

import com.mine.planning.websockets.LogWebSocketHandler;
import org.springframework.context.annotation.Configuration;
import org.springframework.web.socket.config.annotation.EnableWebSocket;
import org.springframework.web.socket.config.annotation.WebSocketConfigurer;
import org.springframework.web.socket.config.annotation.WebSocketHandlerRegistry;

@Configuration
@EnableWebSocket
public class WebSocketConfig implements WebSocketConfigurer {

    private final WsHandshakeInterceptor wsHandshakeInterceptor;
    private final LogWebSocketHandler logWebSocketHandler;

    public WebSocketConfig(WsHandshakeInterceptor wsHandshakeInterceptor, LogWebSocketHandler logWebSocketHandler) {
        this.wsHandshakeInterceptor = wsHandshakeInterceptor;
        this.logWebSocketHandler = logWebSocketHandler;
    }

    @Override
    public void registerWebSocketHandlers(WebSocketHandlerRegistry registry) {
        registry.addHandler(logWebSocketHandler, "/ws")
                .setAllowedOrigins("*")
                .addInterceptors(wsHandshakeInterceptor);
    }
}


