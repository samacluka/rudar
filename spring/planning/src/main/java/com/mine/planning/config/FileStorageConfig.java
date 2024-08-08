package com.mine.planning.config;

import com.mine.planning.services.storage.interfaces.FileStorageService;
import com.mine.planning.services.storage.AzureFileStorageService;
import com.mine.planning.services.storage.LocalFileStorageService;

import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.context.annotation.Primary;

@Configuration
public class FileStorageConfig {

    @Bean
    @Primary
    @ConditionalOnProperty(name = "file.storage.type", havingValue = "local")
    public FileStorageService localFileStorageService() {
        return new LocalFileStorageService();
    }

    @Bean
    @ConditionalOnProperty(name = "file.storage.type", havingValue = "azure")
    public FileStorageService azureFileStorageService() {
        return new AzureFileStorageService();
    }
}

