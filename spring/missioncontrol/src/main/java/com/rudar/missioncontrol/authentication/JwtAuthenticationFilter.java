package com.rudar.missioncontrol.authentication;

import com.rudar.missioncontrol.config.AppProperties;
import jakarta.servlet.FilterChain;
import jakarta.servlet.ServletException;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import lombok.RequiredArgsConstructor;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.lang.NonNull;
import org.springframework.security.authentication.UsernamePasswordAuthenticationToken;
import org.springframework.security.core.Authentication;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.security.core.userdetails.UserDetails;
import org.springframework.security.core.userdetails.UsernameNotFoundException;
import org.springframework.security.web.authentication.WebAuthenticationDetailsSource;
import org.springframework.web.filter.OncePerRequestFilter;
import org.springframework.util.AntPathMatcher;

import java.io.IOException;
import java.net.InetAddress;
import java.net.UnknownHostException;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.util.Arrays;

@RequiredArgsConstructor
public class JwtAuthenticationFilter extends OncePerRequestFilter {

    private static final Logger LOG = LoggerFactory.getLogger(JwtAuthenticationFilter.class);
    private static final AntPathMatcher PATH_MATCHER = new AntPathMatcher();

    private final AuthUserDetailsService authUserDetailsService;
    private final JwtService jwtService;
    private final AppProperties appProperties;

    @Override
    protected boolean shouldNotFilter(@NonNull HttpServletRequest request) {
        String path = request.getRequestURI();
        return Arrays.stream(SecurityConstants.PUBLIC_PATHS)
                .anyMatch(pattern -> PATH_MATCHER.match(pattern, path));
    }

    @Override
    protected void doFilterInternal(@NonNull HttpServletRequest request, @NonNull HttpServletResponse response, @NonNull FilterChain filterChain) throws ServletException, IOException {
        try {
            if (!checkAuthorization(request) && !checkApiKey(request)) {
                LOG.warn("Unauthorized request from {}", request.getRemoteAddr());
                response.sendError(HttpServletResponse.SC_UNAUTHORIZED, "Unauthorized");
                return;
            }
        } catch (Exception e) {
            LOG.error("Authentication error", e);
            response.sendError(HttpServletResponse.SC_INTERNAL_SERVER_ERROR, "Authentication Error");
            return;
        }

        filterChain.doFilter(request, response);
    }

    private boolean checkAuthorization(HttpServletRequest request) {
        String authorizationHeader = request.getHeader("Authorization");
        String username = null;
        String token = null;

        if (authorizationHeader != null && authorizationHeader.startsWith("Bearer ")) {
            token = authorizationHeader.substring(7);
            username = jwtService.extractUsername(token);
        }

        if (username == null || SecurityContextHolder.getContext().getAuthentication() != null) {
            return false;
        }

        try {
            UserDetails userDetails = authUserDetailsService.loadUserByUsername(username);
            if (jwtService.validateToken(token, userDetails.getUsername())) {
                UsernamePasswordAuthenticationToken authToken = new UsernamePasswordAuthenticationToken(
                        userDetails, null, userDetails.getAuthorities());
                authToken.setDetails(new WebAuthenticationDetailsSource().buildDetails(request));
                SecurityContextHolder.getContext().setAuthentication(authToken);
                return true;
            }
        } catch (UsernameNotFoundException e) {
            LOG.debug("User not found: {}", username);
        }
        return false;
    }

    private boolean checkApiKey(HttpServletRequest request) {
        if (!isAllowedEnvironment(request)) {
            LOG.debug("API key usage not permitted in current environment");
            return false;
        }

        String requestKey = request.getHeader("X-API-KEY");
        String apiKey = appProperties.getApiKey();

        if (requestKey == null || apiKey == null) {
            return false;
        }

        if (!constantTimeEquals(requestKey, apiKey)) {
            LOG.warn("Invalid API key attempt from {}", request.getRemoteAddr());
            return false;
        }

        Authentication auth = new ApiKeyAuthenticationToken(apiKey);
        SecurityContextHolder.getContext().setAuthentication(auth);
        return true;
    }

    private boolean isAllowedEnvironment(HttpServletRequest request) {
        // Allow if HTTPS, localhost, or private IP
        return request.isSecure() || isLocalhost(request) || isPrivateNetwork(request);
    }

    private boolean isLocalhost(HttpServletRequest request) {
        try {
            InetAddress remoteAddress = InetAddress.getByName(request.getRemoteAddr());
            return remoteAddress.isLoopbackAddress();
        } catch (UnknownHostException e) {
            return false;
        }
    }

    private boolean isPrivateNetwork(HttpServletRequest request) {
        try {
            InetAddress remoteAddress = InetAddress.getByName(request.getRemoteAddr());
            return remoteAddress.isSiteLocalAddress() || matchesPrivateSubnet(remoteAddress);
        } catch (UnknownHostException e) {
            return false;
        }
    }

    private boolean matchesPrivateSubnet(InetAddress address) {
        String hostAddress = address.getHostAddress();
        for (String prefix : SecurityConstants.PRIVATE_IP_PREFIXES) {
            if (hostAddress.startsWith(prefix)) {
                return true;
            }
        }
        return false;
    }

    private static boolean constantTimeEquals(String a, String b) {
        if (a == null || b == null) {
            return false;
        }
        return MessageDigest.isEqual(a.getBytes(StandardCharsets.UTF_8), b.getBytes(StandardCharsets.UTF_8));
    }
}

