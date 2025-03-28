package com.rudar.missioncontrol.authentication;

import org.springframework.http.HttpStatus;
import org.springframework.http.server.ServerHttpRequest;
import org.springframework.http.server.ServerHttpResponse;
import org.springframework.lang.NonNull;
import org.springframework.lang.Nullable;
import org.springframework.stereotype.Component;
import org.springframework.web.socket.WebSocketHandler;
import org.springframework.web.socket.server.HandshakeInterceptor;

import java.net.URI;
import java.util.List;
import java.util.Map;
import java.util.Optional;

@Component
public class WsHandshakeInterceptor implements HandshakeInterceptor {

    private final JwtService jwtService;

    public WsHandshakeInterceptor(JwtService jwtService) {
        this.jwtService = jwtService;
    }

    @Override
    public boolean beforeHandshake(@NonNull ServerHttpRequest request, @NonNull ServerHttpResponse response, @NonNull WebSocketHandler wsHandler, @NonNull Map<String, Object> attributes) throws Exception {
        String token = getQueryParam(request, "token").orElse(null);

        if (token != null) {
            String username = jwtService.extractUsername(token);
            if (jwtService.validateToken(token, username)) {
                attributes.put("username", username);
                return true;
            }
        }

        response.setStatusCode(HttpStatus.UNAUTHORIZED);
        return false;
    }

    @Override
    public void afterHandshake(@NonNull ServerHttpRequest request, @NonNull ServerHttpResponse response, @NonNull WebSocketHandler wsHandler, @Nullable Exception exception) {
        // After handshake
    }

    public Optional<String> getQueryParam(ServerHttpRequest request, String paramName) {
        URI uri = request.getURI();
        String query = uri.getQuery();

        if (query != null) {
            Map<String, List<String>> queryParams = org.springframework.web.util.UriComponentsBuilder.fromUri(uri)
                    .build()
                    .getQueryParams();

            List<String> values = queryParams.get(paramName);
            if (values != null && !values.isEmpty()) {
                return Optional.of(values.getFirst());
            }
        }

        return Optional.empty();
    }
}