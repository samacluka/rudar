package com.mine.planning.utils;

import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.mine.planning.services.communication.FlaskService;
import lombok.AccessLevel;
import lombok.NoArgsConstructor;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

@NoArgsConstructor(access = AccessLevel.PRIVATE)
public class JSON {

    private static final Logger LOG = LoggerFactory.getLogger(JSON.class);
    private final static ObjectMapper objectMapper;

    static {
        objectMapper = new ObjectMapper();
    }

    public static <T> String stringify(T object){
        try {
            return objectMapper.writeValueAsString(object);
        } catch(JsonProcessingException e){
            LOG.error(e.getMessage());
            return null;
        }
    }

    public static <T> T parse(String json, Class<T> clazz) {
        try {
            return objectMapper.readValue(json, clazz);
        } catch(JsonProcessingException e){
            LOG.error(e.getMessage());
            return null;
        }
    }

}
