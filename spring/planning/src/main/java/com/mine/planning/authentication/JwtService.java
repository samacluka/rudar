package com.mine.planning.authentication;

import com.mine.planning.config.AppProperties;
import io.jsonwebtoken.*;
import io.jsonwebtoken.security.Keys;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.security.Key;
import java.util.Date;

@Service
public class JwtService {

    @Autowired
    AppProperties appProperties;

    public String generateToken(String username) {
        Key key = Keys.hmacShaKeyFor(appProperties.getSecretKey().getBytes());

        return Jwts.builder()
                .setSubject(username)
                .setIssuedAt(new Date())
                .setExpiration(new Date(System.currentTimeMillis() + 1000 * 60 * 60 * 10)) // 10 hours
                .signWith(key, SignatureAlgorithm.HS256)
                .compact();
    }

    public boolean validateToken(String token, String username) {
        return username.equals(extractUsername(token)) && !isTokenExpired(token);
    }

    public String extractUsername(String token) {
        Key key = Keys.hmacShaKeyFor(appProperties.getSecretKey().getBytes()); // Convert secret key to bytes

        return Jwts.parserBuilder()   // Use parserBuilder
                .setSigningKey(key)   // Set the signing key
                .build()              // Build the parser
                .parseClaimsJws(token)
                .getBody()
                .getSubject();
    }

    public Date getExpiry(String token) {
        Key key = Keys.hmacShaKeyFor(appProperties.getSecretKey().getBytes()); // Convert secret key to bytes

        return Jwts.parserBuilder()   // Use parserBuilder
                .setSigningKey(key)   // Set the signing key
                .build()              // Build the parser
                .parseClaimsJws(token)
                .getBody()
                .getExpiration();
    }

    private boolean isTokenExpired(String token) {
        return getExpiry(token).before(new Date());
    }
}

