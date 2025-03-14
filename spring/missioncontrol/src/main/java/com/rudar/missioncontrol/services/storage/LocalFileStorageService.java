package com.rudar.missioncontrol.services.storage;

import com.rudar.missioncontrol.config.AppProperties;
import com.rudar.missioncontrol.services.storage.interfaces.FileStorageService;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.io.File;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.function.BiConsumer;
import java.util.stream.Stream;

@Service
public class LocalFileStorageService implements FileStorageService {

    private static final Logger LOG = LoggerFactory.getLogger(LocalFileStorageService.class);

    @Autowired
    private AppProperties appProperties;

    @Override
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

    @Override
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

    @Override
    public void forEachPDF(BiConsumer<String, String> method){
        Path pdfRoot = Paths.get(appProperties.getFileStorageLocation());
        try (Stream<Path> stream = Files.walk(pdfRoot)) {
            stream.filter(this::isPDF)
                    .forEach(path -> {
                        String directoryPath = path.getParent().toAbsolutePath().toString();
                        String fileName = path.getFileName().toString();
                        method.accept(directoryPath, fileName);
                    });
        } catch (IOException e) {
            LOG.error(e.getMessage());
        }
    }

    private boolean isPDF(Path path){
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

