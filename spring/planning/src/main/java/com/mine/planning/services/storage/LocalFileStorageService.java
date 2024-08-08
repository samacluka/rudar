package com.mine.planning.services.storage;

import com.mine.planning.services.storage.interfaces.FileStorageService;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

import java.io.File;
import java.nio.file.DirectoryStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.io.IOException;
import java.util.ArrayList;
import java.util.List;

@Service
public class LocalFileStorageService implements FileStorageService {

    @Value("${file.storage.directory}")
    private String storageLocation;

    @Override
    public boolean saveFile(String filename, byte[] content) {
        if (!new File(storageLocation).exists()){
            System.out.println(String.format("Invalid storage directory (%s).", storageLocation));
            return Boolean.FALSE;
        }

        try {
            Files.write(Paths.get(storageLocation, filename), content);
            return Boolean.TRUE;
        } catch (IOException e) {
            e.printStackTrace();
        }

        return Boolean.FALSE;
    }

    @Override
    public byte[] readFile(String filename) {
        if (!new File(storageLocation).exists()){
            System.out.println(String.format("Invalid storage directory (%s).", storageLocation));
            return null;
        }

        try {
            return Files.readAllBytes(Paths.get(storageLocation, filename));
        } catch (IOException e) {
            e.printStackTrace();
            return null;
        }
    }

    @Override
    public List<String> listFileNames() {
        List<String> fileList = new ArrayList<>();
        try (DirectoryStream<Path> stream = Files.newDirectoryStream(Paths.get(storageLocation))) {
            for (Path path : stream) {
                fileList.add(path.getFileName().toString());
            }
        } catch (IOException e) {
            e.printStackTrace();
        }
        return fileList;
    }
}

