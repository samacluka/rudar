package com.mine.planning.services.storage;

import com.azure.storage.blob.BlobContainerClient;
import com.azure.storage.blob.BlobContainerClientBuilder;
import com.azure.storage.blob.models.BlobItem;
import com.mine.planning.config.AppProperties;
import com.mine.planning.services.storage.interfaces.FileStorageService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.util.function.BiConsumer;
import java.util.function.Consumer;

@Service
public class AzureFileStorageService implements FileStorageService {

    @Autowired
    private AppProperties appProperties;

    private final BlobContainerClient containerClient;

    public AzureFileStorageService() {
        if(appProperties == null || appProperties.getFileStorageConnectionString() == null || appProperties.getFileStorageConnectionString().isBlank() || appProperties.getFileStorageContainerName() == null || appProperties.getFileStorageContainerName().isBlank()){
            this.containerClient = null;
        }
        else {
            this.containerClient = new BlobContainerClientBuilder()
                    .connectionString(appProperties.getFileStorageConnectionString())
                    .containerName(appProperties.getFileStorageContainerName())
                    .buildClient();
        }
    }

    @Override
    public String saveFile(String filename, byte[] content) {
        containerClient.getBlobClient(filename).upload(new ByteArrayInputStream(content), content.length, true);
        return appProperties.getFileStorageContainerName();
    }

    @Override
    public byte[] readFile(String filename) {
        ByteArrayOutputStream outputStream = new ByteArrayOutputStream();
        containerClient.getBlobClient(filename).downloadStream(outputStream);
        return outputStream.toByteArray();
    }

    @Override
    public void forEachPDF(BiConsumer<String, String> method) {
        for (BlobItem blobItem : containerClient.listBlobs()) {
            method.accept(appProperties.getFileStorageContainerName(), blobItem.getName());
        }
    }
}

