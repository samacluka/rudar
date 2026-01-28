package com.rudar.missioncontrol.services.scheduled;

import com.rudar.missioncontrol.config.AppProperties;
import com.rudar.missioncontrol.models.entities.Report;
import com.rudar.missioncontrol.repositories.ReportsRepository;

import com.rudar.missioncontrol.services.storage.LocalFileStorageService;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.util.StringUtils;

import jakarta.persistence.EntityManager;
import jakarta.persistence.PersistenceContext;
import jakarta.persistence.TypedQuery;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.stream.Stream;

@Service
public class ReportReconciliationService {

    private static final Logger logger = LoggerFactory.getLogger(ReportReconciliationService.class);
    private static final int BATCH_SIZE = 1000;
    private static final int FILE_PROCESSING_BATCH = 5000;
    private static final DateTimeFormatter DATE_FORMATTER = DateTimeFormatter.ofPattern("yyyy-MM-dd HH:mm:ss");

    @Autowired
    private AppProperties appProperties;

    @Autowired
    private ReportsRepository reportsRepository;

    @PersistenceContext
    private EntityManager entityManager;

    @Transactional
    public void reconcileReports() {
        logger.info("Starting report reconciliation process at {}", LocalDateTime.now());

        long startTime = System.currentTimeMillis();
        Path baseDir = Paths.get(appProperties.getFileStorageLocation());

        try {
            if (!Files.exists(baseDir)) {
                logger.warn("File storage location does not exist: {}", baseDir);
                return;
            }

            // Step 1: Reconcile in batches - find missing files in filesystem
            reconcileMissingFiles(baseDir);

            // Step 2: Find and add new files that exist in filesystem but not in database
            reconcileNewFiles(baseDir);

            long endTime = System.currentTimeMillis();
            logger.info("Reconciliation completed successfully in {} ms", (endTime - startTime));

        } catch (Exception e) {
            logger.error("Error during report reconciliation", e);
            throw new ReconciliationException("Failed to reconcile reports", e);
        }
    }

    private void reconcileMissingFiles(Path baseDir) {
        int page = 0;
        boolean hasMore = true;

        while (hasMore) {
            Pageable pageable = PageRequest.of(page, BATCH_SIZE);
            Page<Report> reportPage = reportsRepository.findAll(pageable);

            List<Report> reportsToUpdate = new ArrayList<>();

            for (Report report : reportPage.getContent()) {
                Path reportFilePath = resolveReportFilePath(report, baseDir);
                if (reportFilePath == null || !Files.exists(reportFilePath)) {
                    updateMissingFileNote(report);
                    reportsToUpdate.add(report);

                    if (reportsToUpdate.size() >= BATCH_SIZE / 10) { // Update in smaller batches
                        reportsRepository.saveAll(reportsToUpdate);
                        reportsToUpdate.clear();
                        entityManager.clear(); // Clear persistence context to free memory
                    }
                }
            }

            // Save any remaining reports
            if (!reportsToUpdate.isEmpty()) {
                reportsRepository.saveAll(reportsToUpdate);
                entityManager.clear();
            }

            hasMore = reportPage.hasNext();
            page++;

            logger.debug("Processed {} pages for missing file check", page);

            // Clear session periodically
            if (page % 10 == 0) {
                entityManager.clear();
            }
        }
    }

    private void updateMissingFileNote(Report report) {
        String timestamp = LocalDateTime.now().format(DATE_FORMATTER);
        String missingNote = String.format("[%s] PDF file is missing from filesystem", timestamp);

        if (!StringUtils.hasText(report.getNotes())) {
            report.setNotes(missingNote);
        } else if (!report.getNotes().contains("PDF file is missing")) {
            // Append only if not already noted
            report.setNotes(report.getNotes() + "\n" + missingNote);
        }
        // If already noted, don't update to avoid infinite note growth
    }

    private void reconcileNewFiles(Path baseDir) throws IOException {
        Map<String, List<String>> batchByDirectory = new HashMap<>();
        int batchCount = 0;
        int created = 0;

        try (Stream<Path> walk = Files.walk(baseDir)) {
            for (Path path : (Iterable<Path>) walk::iterator) {
                if (!LocalFileStorageService.isPDF(path)) {
                    continue;
                }

                String directory = path.getParent().toAbsolutePath().toString();
                String name = path.getFileName().toString();

                batchByDirectory.computeIfAbsent(directory, key -> new ArrayList<>()).add(name);
                batchCount++;

                if (batchCount >= FILE_PROCESSING_BATCH) {
                    created += processNewFilesBatch(batchByDirectory);
                    batchByDirectory.clear();
                    batchCount = 0;
                }
            }
        }

        if (batchCount > 0) {
            created += processNewFilesBatch(batchByDirectory);
        }

        logger.info("Added {} new PDF files to database", created);
    }

    private int processNewFilesBatch(Map<String, List<String>> batchByDirectory) {
        List<Report> newReports = new ArrayList<>();
        int created = 0;

        for (Map.Entry<String, List<String>> entry : batchByDirectory.entrySet()) {
            String directory = entry.getKey();
            List<String> names = entry.getValue();

            Set<String> existingNames = new HashSet<>(getExistingNamesBatch(directory, names));
            for (String name : names) {
                if (!existingNames.contains(name)) {
                    newReports.add(createReport(directory, name));
                }

                if (newReports.size() >= BATCH_SIZE) {
                    created += saveNewReports(newReports);
                    newReports.clear();
                }
            }
        }

        if (!newReports.isEmpty()) {
            created += saveNewReports(newReports);
        }

        return created;
    }

    private List<String> getExistingNamesBatch(String directory, List<String> names) {
        if (names.isEmpty()) {
            return List.of();
        }

        TypedQuery<String> query = entityManager.createQuery(
                "SELECT r.name FROM Report r WHERE r.path = :path AND r.name IN :names",
                String.class
        );
        query.setParameter("path", directory);
        query.setParameter("names", names);
        return query.getResultList();
    }

    private int saveNewReports(List<Report> reports) {
        reportsRepository.saveAll(reports);
        entityManager.clear();
        return reports.size();
    }

    private Report createReport(String directory, String name) {
        Report report = new Report();
        report.setPath(directory);
        report.setName(name);
        report.setIsIgnored(Boolean.FALSE);
        return report;
    }

    private Path resolveReportFilePath(Report report, Path baseDir) {
        if (report.getPath() == null || report.getName() == null) {
            return null;
        }

        Path reportPath = Paths.get(report.getPath(), report.getName());
        if (!reportPath.isAbsolute()) {
            reportPath = baseDir.resolve(reportPath).normalize();
        }

        return reportPath;
    }

    // Optional: Add method to clean up old missing file notes
    @Transactional
    public void cleanupOldMissingNotes(int daysToKeep) {
        LocalDateTime cutoff = LocalDateTime.now().minusDays(daysToKeep);
        String cutoffStr = cutoff.format(DATE_FORMATTER);

        int page = 0;
        boolean hasMore = true;

        while (hasMore) {
            Pageable pageable = PageRequest.of(page, BATCH_SIZE);
            Page<Report> reportPage = reportsRepository.findByNotesContaining("PDF file is missing", pageable);

            List<Report> reportsToClean = new ArrayList<>();

            for (Report report : reportPage.getContent()) {
                if (shouldCleanNote(report.getNotes(), cutoffStr)) {
                    report.setNotes(removeOldMissingNotes(report.getNotes(), cutoffStr));
                    reportsToClean.add(report);
                }
            }

            if (!reportsToClean.isEmpty()) {
                reportsRepository.saveAll(reportsToClean);
                entityManager.clear();
            }

            hasMore = reportPage.hasNext();
            page++;
        }
    }

    private boolean shouldCleanNote(String notes, String cutoff) {
        if (!StringUtils.hasText(notes)) return false;

        // Simple check - if the note contains a timestamp before cutoff
        // This is simplified; you might want more sophisticated parsing
        return notes.contains("PDF file is missing");
    }

    private String removeOldMissingNotes(String notes, String cutoff) {
        // Remove lines containing "PDF file is missing" with timestamps before cutoff
        String[] lines = notes.split("\n");
        StringBuilder newNotes = new StringBuilder();

        for (String line : lines) {
            if (!line.contains("PDF file is missing") ||
                    line.compareTo(cutoff) >= 0) { // Keep if timestamp is after cutoff
                if (!newNotes.isEmpty()) newNotes.append("\n");
                newNotes.append(line);
            }
        }

        return newNotes.toString().trim();
    }
}

// Custom exception for reconciliation errors
class ReconciliationException extends RuntimeException {
    public ReconciliationException(String message) {
        super(message);
    }

    public ReconciliationException(String message, Throwable cause) {
        super(message, cause);
    }
}
