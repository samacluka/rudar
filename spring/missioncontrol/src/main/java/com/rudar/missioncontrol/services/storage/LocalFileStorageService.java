package com.rudar.missioncontrol.services.storage;

import com.rudar.missioncontrol.config.AppProperties;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.core.io.Resource;
import org.springframework.core.io.UrlResource;
import org.springframework.stereotype.Service;

import java.io.File;
import java.io.IOException;
import java.net.MalformedURLException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.function.BiConsumer;
import java.util.stream.Stream;

@Service
public class LocalFileStorageService {

    private static final Logger LOG = LoggerFactory.getLogger(LocalFileStorageService.class);

    @Autowired
    private AppProperties appProperties;

    public String saveFile(String filename, byte[] content) {
        if (!new File(appProperties.getFileStorageLocation()).exists()){
            LOG.info(String.format("Invalid storage directory (%s).", appProperties.getFileStorageLocation()));
            return null;
        }

        try {
            Files.write(Paths.get(appProperties.getFileStorageLocation(), filename), content);
            return appProperties.getFileStorageLocation();
        } catch (IOException e) {
            LOG.error(e.getMessage());
        }

        return null;
    }

    public byte[] readFile(String filename) {
        if (!new File(appProperties.getFileStorageLocation()).exists()){
            LOG.info(String.format("Invalid storage directory (%s).", appProperties.getFileStorageLocation()));
            return null;
        }

        try {
            return Files.readAllBytes(Paths.get(appProperties.getFileStorageLocation(), filename));
        } catch (IOException e) {
            LOG.error(e.getMessage());
            return null;
        }
    }

    public void forEachPDF(BiConsumer<String, String> method){
        Path pdfRoot = Paths.get(appProperties.getFileStorageLocation());
        try (Stream<Path> stream = Files.walk(pdfRoot)) {
            stream.filter(LocalFileStorageService::isPDF)
                    .forEach(path -> {
                        String directoryPath = path.getParent().toAbsolutePath().toString();
                        String fileName = path.getFileName().toString();
                        method.accept(directoryPath, fileName);
                    });
        } catch (IOException e) {
            LOG.error(e.getMessage());
        }
    }

    public Resource loadFileAsResource(String filename) {
        if (!new File(appProperties.getFileStorageLocation()).exists()) {
            LOG.info(String.format("Invalid storage directory (%s).", appProperties.getFileStorageLocation()));
            return null;
        }

        try {
            Path filePath = Paths.get(appProperties.getFileStorageLocation(), filename);
            Resource resource = new UrlResource(filePath.toUri());
            if (resource.exists() && resource.isReadable()) {
                return resource;
            } else {
                LOG.info(String.format("File %s not found or not readable.", filePath));
                return null;
            }
        } catch (MalformedURLException e) {
            LOG.error(e.getMessage());
            return null;
        }
    }

    public static boolean isPDF(Path path){
        try {
            return !Files.isDirectory(path)
                    && (
                        "application/pdf".equals(Files.probeContentType(path))
                        || path.getFileName().toString().contains(".pdf")
                    );
        } catch (IOException e) {
            throw new RuntimeException(e);
        }
    }
}

