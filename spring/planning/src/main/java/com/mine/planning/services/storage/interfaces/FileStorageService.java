package com.mine.planning.services.storage.interfaces;

import java.util.List;

public interface FileStorageService {
    boolean saveFile(String filename, byte[] content);
    byte[] readFile(String filename);
    List<String> listFileNames();
}
