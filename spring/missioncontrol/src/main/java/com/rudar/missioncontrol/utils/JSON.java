package com.rudar.missioncontrol.utils;

import com.fasterxml.jackson.annotation.JsonInclude;
import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.databind.ObjectMapper;
import lombok.AccessLevel;
import lombok.NoArgsConstructor;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

@NoArgsConstructor(access = AccessLevel.PRIVATE)
public class JSON {

    private static final Logger LOG = LoggerFactory.getLogger(JSON.class);
    private final static ObjectMapper objectMapper;
    private final static ObjectMapper objectNotNullMapper;

    static {
        objectMapper = new ObjectMapper();

        objectNotNullMapper = new ObjectMapper();
        objectNotNullMapper.setSerializationInclusion(JsonInclude.Include.NON_NULL);
    }

    public static <T> String stringify(T object){
        try {
            return objectMapper.writeValueAsString(object);
        } catch(JsonProcessingException e){
            LOG.error(e.getMessage());
            return null;
        }
    }

    public static <T> String stringifyExcludeNull(T object){
        try {
            return objectNotNullMapper.writeValueAsString(object);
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
