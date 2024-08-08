package com.mine.planning.services.communication;

import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.springframework.stereotype.Service;

import javax.net.ssl.SSLSession;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpHeaders;
import java.net.http.HttpRequest;
import java.net.http.HttpRequest.BodyPublishers;
import java.net.http.HttpResponse;
import java.util.Optional;

@Service
public class HttpClientService {

    private final HttpClient httpClient;
    private final ObjectMapper objectMapper;

    public HttpClientService() {
        this.httpClient = HttpClient.newHttpClient();
        this.objectMapper = new ObjectMapper();
    }

    /* ********************** */
    /* ********************** */
    /* ******** GET ********* */
    /* ********************** */
    /* ********************** */

    public void get(String uriStr) {
        URI uri = URI.create(uriStr);
        this.get(uri);
    }

    public void get(URI uri) {
        HttpRequest request = HttpRequest.newBuilder()
                .uri(uri)
                .GET()
                .build();

        httpClient.sendAsync(request, HttpResponse.BodyHandlers.ofString());
    }

    public <T> HttpResponse<T> get(String uriStr, Class<T> responseType) {
        return this.get(URI.create(uriStr), responseType);
    }

    public <T> HttpResponse<T> get(URI uri, Class<T> responseType) {
        HttpRequest request = HttpRequest.newBuilder()
                .uri(uri)
                .GET()
                .build();

        return httpClient.sendAsync(request, HttpResponse.BodyHandlers.ofString())
                .thenApply(response -> mapResponse(response, responseType))
                .join();
    }

    /* *********************** */
    /* *********************** */
    /* ******** POST ********* */
    /* *********************** */
    /* *********************** */

    public <R> void post(String uriStr, R requestBody) {
        try {
            String requestBodyStr = this.objectMapper.writeValueAsString(requestBody);
            this.post(URI.create(uriStr), requestBodyStr);
        } catch(JsonProcessingException e) {
            e.printStackTrace();
        }
    }

    public <R> void post(URI uri, R requestBody) {
        try {
            String requestBodyStr = this.objectMapper.writeValueAsString(requestBody);
            this.post(uri, requestBodyStr);
        } catch(JsonProcessingException e) {
            e.printStackTrace();
        }
    }

    public void post(String uriStr, String requestBody) {
        URI uri = URI.create(uriStr);
        this.post(uri, requestBody);
    }

    public void post(URI uri, String requestBody) {
        HttpRequest request = HttpRequest.newBuilder()
                .uri(uri)
                .header("Content-Type", "application/json")
                .POST(BodyPublishers.ofString(requestBody == null ? "" : requestBody))
                .build();

        httpClient.sendAsync(request, HttpResponse.BodyHandlers.ofString());
    }

    public <R, T> HttpResponse<T> post(String uriStr, R requestBody, Class<T> responseType) {
        try {
            URI uri = URI.create(uriStr);
            String requestBodyStr = this.objectMapper.writeValueAsString(requestBody);
            return this.post(uri, requestBodyStr, responseType);
        } catch(JsonProcessingException e) {
            e.printStackTrace();
            return null;
        }
    }

    public <R, T> HttpResponse<T> post(URI uri, R requestBody, Class<T> responseType) {
        try {
            String requestBodyStr = this.objectMapper.writeValueAsString(requestBody);
            return this.post(uri, requestBodyStr, responseType);
        } catch(JsonProcessingException e) {
            e.printStackTrace();
            return null;
        }
    }

    public <T> HttpResponse<T> post(String uriStr, String requestBody, Class<T> responseType) {
        URI uri = URI.create(uriStr);
        return this.post(uri, requestBody, responseType);
    }

    public <T> HttpResponse<T> post(URI uri, String requestBody, Class<T> responseType) {
        HttpRequest request = HttpRequest.newBuilder()
                .uri(uri)
                .header("Content-Type", "application/json")
                .POST(BodyPublishers.ofString(requestBody == null ? "" : requestBody))
                .build();

        return httpClient.sendAsync(request, HttpResponse.BodyHandlers.ofString())
                .thenApply(response -> mapResponse(response, responseType))
                .join();
    }

    /* ********************** */
    /* ********************** */
    /* ******** PUT ********* */
    /* ********************** */
    /* ********************** */

    public <R> void put(String uriStr, R requestBody) {
        try {
            URI uri = URI.create(uriStr);
            String requestBodyStr = this.objectMapper.writeValueAsString(requestBody);
            this.put(uri, requestBodyStr);
        } catch(JsonProcessingException e) {
            e.printStackTrace();
        }
    }

    public <R> void put(URI uri, R requestBody) {
        try {
            String requestBodyStr = this.objectMapper.writeValueAsString(requestBody);
            this.put(uri, requestBodyStr);
        } catch(JsonProcessingException e) {
            e.printStackTrace();
        }
    }

    public void put(String uriStr, String requestBody) {
        this.put(URI.create(uriStr), requestBody);
    }

    public void put(URI uri, String requestBody) {
        HttpRequest request = HttpRequest.newBuilder()
                .uri(uri)
                .header("Content-Type", "application/json")
                .PUT(BodyPublishers.ofString(requestBody == null ? "" : requestBody))
                .build();

        httpClient.sendAsync(request, HttpResponse.BodyHandlers.ofString());
    }

    public <R, T> HttpResponse<T> put(String uriStr, R requestBody, Class<T> responseType) {
        try {
            String requestBodyStr = this.objectMapper.writeValueAsString(requestBody);
            return this.put(URI.create(uriStr), requestBodyStr, responseType);
        } catch(JsonProcessingException e) {
            e.printStackTrace();
            return null;
        }
    }

    public <R, T> HttpResponse<T> put(URI uri, R requestBody, Class<T> responseType) {
        try {
            String requestBodyStr = this.objectMapper.writeValueAsString(requestBody);
            return this.put(uri, requestBodyStr, responseType);
        } catch(JsonProcessingException e) {
            e.printStackTrace();
            return null;
        }
    }

    public <T> HttpResponse<T> put(String uriStr, String requestBody, Class<T> responseType) {
        return this.put(URI.create(uriStr), requestBody, responseType);
    }

    public <T> HttpResponse<T> put(URI uri, String requestBody, Class<T> responseType) {
        HttpRequest request = HttpRequest.newBuilder()
                .uri(uri)
                .header("Content-Type", "application/json")
                .PUT(BodyPublishers.ofString(requestBody == null ? "" : requestBody))
                .build();

        return httpClient.sendAsync(request, HttpResponse.BodyHandlers.ofString())
                .thenApply(response -> mapResponse(response, responseType))
                .join();
    }

    /* *************************** */
    /* *************************** */
    /* ******** PRIVATE ********** */
    /* *************************** */
    /* *************************** */

    private <T> HttpResponse<T> mapResponse(HttpResponse<String> response, Class<T> responseType) {
        int statusCode = response.statusCode();
        HttpHeaders headers = response.headers();
        T body = null;
        if (response.body() != null && !response.body().isEmpty()) {
            body = deserialize(response.body(), responseType);
        }
        return new CustomHttpResponse<>(statusCode, headers, body);
    }

    private <T> T deserialize(String responseBody, Class<T> responseType) {
        try {
            return objectMapper.readValue(responseBody, responseType);
        } catch (Exception e) {
            throw new RuntimeException("Failed to deserialize response body", e);
        }
    }

    private record CustomHttpResponse<T>(int statusCode, HttpHeaders headers, T body) implements HttpResponse<T> {

        static String NOT_IMPLEMENTED = "Not implemented";

        @Override
        public HttpRequest request() {
            throw new UnsupportedOperationException(NOT_IMPLEMENTED);
        }

        @Override
        public Optional<HttpResponse<T>> previousResponse() {
            throw new UnsupportedOperationException(NOT_IMPLEMENTED);
        }

        @Override
        public Optional<SSLSession> sslSession() {
            throw new UnsupportedOperationException(NOT_IMPLEMENTED);
        }

        @Override
        public URI uri() {
            throw new UnsupportedOperationException(NOT_IMPLEMENTED);
        }

        @Override
        public HttpClient.Version version() {
            throw new UnsupportedOperationException(NOT_IMPLEMENTED);
        }

        @Override
        public boolean equals(Object obj) {
            throw new UnsupportedOperationException(NOT_IMPLEMENTED);
        }

        @Override
        public int hashCode() {
            throw new UnsupportedOperationException(NOT_IMPLEMENTED);
        }

        @Override
        public String toString() {
            throw new UnsupportedOperationException(NOT_IMPLEMENTED);
        }
    }


}
