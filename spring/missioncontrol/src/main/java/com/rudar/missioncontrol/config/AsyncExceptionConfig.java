package com.rudar.missioncontrol.config;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.aop.interceptor.AsyncUncaughtExceptionHandler;
import org.springframework.context.annotation.Configuration;
import org.springframework.scheduling.annotation.AsyncConfigurer;

@Configuration
public class AsyncExceptionConfig implements AsyncConfigurer {

    private static final Logger LOG = LoggerFactory.getLogger(AsyncExceptionConfig.class);

    @Override
    public AsyncUncaughtExceptionHandler getAsyncUncaughtExceptionHandler() {
        return (ex, method, params) -> {
            LOG.error("Async method error: " + method.getName());
            ex.printStackTrace();
        };
    }
}