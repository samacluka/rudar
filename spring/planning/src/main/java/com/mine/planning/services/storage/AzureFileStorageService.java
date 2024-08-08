package com.mine.planning.services.storage;

import com.azure.storage.blob.BlobContainerClient;
import com.azure.storage.blob.BlobContainerClientBuilder;
import com.azure.storage.blob.models.BlobItem;
import com.mine.planning.services.storage.interfaces.FileStorageService;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.util.ArrayList;
import java.util.List;

@Service
public class AzureFileStorageService implements FileStorageService {

    @Value("${file.storage.connectionString}")
    private String connectionString;

    @Value("${file.storage.containerName}")
    private String containerName;

    private final BlobContainerClient containerClient;

    public AzureFileStorageService() {
        if(connectionString == null || connectionString.isBlank() || containerName == null || containerName.isBlank()){
            this.containerClient = null;
        }
        else {
            this.containerClient = new BlobContainerClientBuilder()
                    .connectionString(connectionString)
                    .containerName(containerName)
                    .buildClient();
        }
    }

    @Override
    public boolean saveFile(String filename, byte[] content) {
        containerClient.getBlobClient(filename).upload(new ByteArrayInputStream(content), content.length, true);
        return Boolean.TRUE;
    }

    @Override
    public byte[] readFile(String filename) {
        ByteArrayOutputStream outputStream = new ByteArrayOutputStream();
        containerClient.getBlobClient(filename).downloadStream(outputStream);
        return outputStream.toByteArray();
    }

    @Override
    public List<String> listFileNames() {
        List<String> fileList = new ArrayList<>();
        for (BlobItem blobItem : containerClient.listBlobs()) {
            fileList.add(blobItem.getName());
        }
        return fileList;
    }
}

