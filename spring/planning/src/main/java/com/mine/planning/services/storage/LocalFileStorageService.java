package com.mine.planning.services.storage;

import com.mine.planning.config.AppProperties;
import com.mine.planning.services.storage.interfaces.FileStorageService;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

import java.io.File;
import java.nio.file.*;
import java.io.IOException;
import java.util.List;
import java.util.function.Consumer;
import java.util.stream.Stream;

@Service
public class LocalFileStorageService implements FileStorageService {

    private static final Logger LOG = LoggerFactory.getLogger(LocalFileStorageService.class);

    @Autowired
    private AppProperties appProperties;

    @Override
    public boolean saveFile(String filename, byte[] content) {
        if (!new File(appProperties.getFileStorageDirectory()).exists()){
            LOG.info(String.format("Invalid storage directory (%s).", appProperties.getFileStorageDirectory()));
            return Boolean.FALSE;
        }

        try {
            Files.write(Paths.get(appProperties.getFileStorageDirectory(), filename), content);
            return Boolean.TRUE;
        } catch (IOException e) {
            LOG.error(e.getMessage());
        }

        return Boolean.FALSE;
    }

    @Override
    public byte[] readFile(String filename) {
        if (!new File(appProperties.getFileStorageDirectory()).exists()){
            LOG.info(String.format("Invalid storage directory (%s).", appProperties.getFileStorageDirectory()));
            return null;
        }

        try {
            return Files.readAllBytes(Paths.get(appProperties.getFileStorageDirectory(), filename));
        } catch (IOException e) {
            LOG.error(e.getMessage());
            return null;
        }
    }

    @Override
    public void forEachPDF(Consumer<String> method){
        pullPDFsToRoot();
        Path pdfRoot = Paths.get(appProperties.getFileStorageDirectory());
        try (Stream<Path> stream = Files.walk(pdfRoot)) {
            stream.filter(this::isPDF)
                    .map(Path::getFileName)
                    .map(Path::toString)
                    .forEach(method);
        } catch (IOException e) {
            LOG.error(e.getMessage());
        }
    }

    private void pullPDFsToRoot(){
        Path pdfRoot = Paths.get(appProperties.getFileStorageDirectory());

        if(!Files.exists(pdfRoot)){
            LOG.info("Directory does not exist");
            return;
        }

        try (Stream<Path> walk = Files.walk(pdfRoot)) {
            List<Path> pdfFiles = walk.filter(this::isPDF).toList();

            for(Path pdf : pdfFiles){
                if(pdf.getParent().equals(pdfRoot)) continue;

                Path target = pdfRoot.resolve(pdf.getFileName());
                Files.move(pdf, target, StandardCopyOption.REPLACE_EXISTING);
                LOG.info("Moved " + pdf + " -> " + target);
            }
        } catch (IOException e) {
            throw new RuntimeException(e);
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

