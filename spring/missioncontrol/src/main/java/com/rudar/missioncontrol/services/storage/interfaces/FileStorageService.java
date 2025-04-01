package com.rudar.missioncontrol.services.storage.interfaces;

import java.util.function.BiConsumer;

public interface FileStorageService {
    String saveFile(String filename, byte[] content);
    byte[] readFile(String filename);
    void forEachPDF(BiConsumer<String, String> method);
}
