package com.rudar.missioncontrol.config;

import com.rudar.missioncontrol.authentication.WsHandshakeInterceptor;
import com.rudar.missioncontrol.websockets.LogWebSocketHandler;
import org.springframework.context.annotation.Configuration;
import org.springframework.lang.NonNull;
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
    public void registerWebSocketHandlers(@NonNull WebSocketHandlerRegistry registry) {
        registry.addHandler(logWebSocketHandler, "/ws")
                .setAllowedOrigins("*")
                .addInterceptors(wsHandshakeInterceptor);
    }
}


