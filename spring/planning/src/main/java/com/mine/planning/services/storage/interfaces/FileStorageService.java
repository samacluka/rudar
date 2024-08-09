package com.mine.planning.services.storage.interfaces;

import java.util.function.Consumer;

public interface FileStorageService {
    boolean saveFile(String filename, byte[] content);
    byte[] readFile(String filename);
    void forEachPDF(Consumer<String> method);
}
