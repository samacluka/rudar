package com.mine.planning.services;

import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.mine.planning.mappers.ReportRowMapper;
import com.mine.planning.models.*;
import com.mine.planning.models.requests.ProcessReportRequest;
import com.mine.planning.models.responses.ReportListResponse;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.namedparam.NamedParameterJdbcTemplate;
import org.springframework.stereotype.Service;
import org.springframework.web.multipart.MultipartFile;

import java.io.File;
import java.io.IOException;
import java.net.URI;
import java.net.URISyntaxException;
import java.net.URL;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.SQLException;
import java.sql.Types;
import java.util.*;

@Service
public class ReportsService {

    @Autowired
    private JdbcTemplate db;

    @Autowired
    private Connection connection;

    @Autowired
    private AnswersService answersService;

    @Autowired
    private BlockService blockService;

    @Autowired
    private SimilaritiesService similaritiesService;

    @Autowired
    private HttpClientService httpClientService;

    @Value("${storage.local.directory}")
    private String DIRECTORY;

    @Value("${flask.host}")
    private String flaskHost;

    @Value("${flask.port}")
    private String flaskPort;

    public Report getById(long id) {
        try {
            return db.queryForObject("SELECT id, name FROM reports WHERE id = ?", new Object[]{id}, new int[]{Types.BIGINT}, new ReportRowMapper());
        } catch (DataAccessException e) {
            e.printStackTrace();
            return null;
        }
    }

    public Report getByName(String name) {
        List<Report> reports = getByNames(Collections.singletonList(name));
        if(reports == null || reports.isEmpty()) return null;
        return reports.getFirst();
    }

    public List<Report> getByNames(List<String> names) {
        String sql = "SELECT id, name FROM reports WHERE name IN (:names)";
        Map<String, Object> params = new HashMap<>();
        params.put("names", names);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        return namedParameterJdbcTemplate.query(sql, params, new ReportRowMapper());
    }

    public ReportListResponse getReportList(String query, Integer limit, Integer offset) {
        boolean isEmpty = query.isBlank();
        query = "%" + query.trim() + "%";
        try {
            Integer totalCount;
            List<Report> reportList;
            
            if(isEmpty) {
                totalCount = db.queryForObject("SELECT COUNT(*) FROM reports WHERE deleted_at IS NULL", Integer.class);
                reportList = db.query("SELECT * FROM reports WHERE deleted_at IS NULL ORDER BY id LIMIT ? OFFSET ?",
                        new Object[]{limit, offset},
                        new int[]{Types.INTEGER, Types.INTEGER},
                        new ReportRowMapper());
            }
            else {
                totalCount = db.queryForObject("SELECT COUNT(*) FROM reports WHERE deleted_at IS NULL AND name LIKE ?",
                        new Object[]{query},
                        new int[]{Types.VARCHAR},
                        Integer.class);
                reportList = db.query("SELECT * FROM reports WHERE deleted_at IS NULL AND name LIKE ? ORDER BY id LIMIT ? OFFSET ?",
                        new Object[]{query, limit, offset},
                        new int[]{Types.VARCHAR, Types.INTEGER, Types.INTEGER},
                        new ReportRowMapper());
            }

            // Step 3: Return both the list of reports and the total count
            return new ReportListResponse(reportList, totalCount);

        } catch (DataAccessException e) {
            e.printStackTrace();
            return new ReportListResponse(Collections.emptyList(), 0); // Return empty list and count 0 on exception
        }
    }

    public List<Report> saveReport(List<Report> reports) {
        String insertSql = "INSERT INTO reports (name) VALUES (?)";
        String updateSql = "UPDATE reports SET name = ? WHERE id = ?";
        List<Report> savedReports = new ArrayList<>();
        for (Report report : reports) {
            if (report.getId() == null) {
                db.update(insertSql, report.getName());
                // Retrieve the generated id and set it to the prompt object if needed
                Long generatedId = db.queryForObject("SELECT LAST_INSERT_ID()", Long.class);
                report.setId(generatedId);
            } else {
                db.update(updateSql, report.getName(), report.getId());
            }
            savedReports.add(report);
        }
        return savedReports;
    }

    public Report createReport(Report report){
        Report dbReport;
        if(report.getName() != null){
            dbReport = getByName(report.getName());
        }
        else {
            return null;
        }

        if(dbReport != null) {
            this.deleteById(dbReport.getId(), Boolean.TRUE);
        }

        return saveReport(Collections.singletonList(report)).getFirst();
    }

    public void processUploadedPDFs(List<MultipartFile> pdfs){
        File directory = new File(DIRECTORY);
        if (!directory.exists()){
            directory.mkdirs();
        }

        for (MultipartFile pdf : pdfs) {
            try {
                // Get the file and save it somewhere
                byte[] bytes = pdf.getBytes();
                Path path = Paths.get(DIRECTORY + File.separator + pdf.getOriginalFilename());
                Files.write(path, bytes);

                // Commit Report
                Report uncommitted = new Report();
                uncommitted.setName(pdf.getOriginalFilename());
                Report report = createReport(uncommitted);

                // Process the file
                ProcessReportRequest processReportRequest = new ProcessReportRequest(pdf.getOriginalFilename(), report.getId());
                String url = String.format("http://%s:%s%s", flaskHost, flaskPort, "/api/processReport");
                httpClientService.post(url, processReportRequest);

                System.out.println("sent to report " + pdf.getOriginalFilename() + " to AI service.");
            } catch (IOException e) {
                e.printStackTrace();
                System.out.println("Failed to send report " + pdf.getOriginalFilename() + " => " + e.getMessage());
            }
        }
    }

    public void processAllPDFs() {
        File directory = new File(DIRECTORY);
        if (!directory.exists()){
            directory.mkdirs();
        }

        if (directory.isDirectory()) {
            File[] files = directory.listFiles();
            
            if (files != null) {
                for (File file : files) {
                    if (file.isFile()) {
                        List<Report> existing = getByNames(Collections.singletonList(file.getName()));
                        if(existing.isEmpty()){
                            Report uncommitted = new Report();
                            uncommitted.setName(file.getName());
                            Report report = createReport(uncommitted);

                            // Process the file
                            ProcessReportRequest processReportRequest = new ProcessReportRequest(file.getName(), report.getId());
                            String url = String.format("http://%s:%s%s", flaskHost, flaskPort, "/api/processReport");
                            httpClientService.post(url, processReportRequest);

                            System.out.println("Processed report: " + file.getName());
                        }
                        else {
                            System.out.println(file.getName() + " already exists in the database");    
                        }
                    } else if (file.isDirectory()) {
                        System.out.println("Directory: " + file.getName());
                    }
                }
            } else {
                System.out.println("The directory is empty or an I/O error occurred.");
            }
        } else {
            System.out.println("The path specified is not a directory.");
        }
    }

    public void deleteById(long id, boolean hard) {
        answersService.deleteByReportId(id, hard);
        similaritiesService.deleteByReportId(id, hard);
        blockService.deleteByReportId(id, hard);

        String sql;
        if(hard){
            sql = "DELETE FROM reports WHERE id = ?";
        } else {
            sql = "UPDATE reports SET deleted_at = NOW() WHERE id = ?";
        }

        try {
            connection.setAutoCommit(false);
            PreparedStatement statement = connection.prepareStatement(sql);
            statement.setLong(1, id);
            statement.execute();

            connection.commit();
        } catch (SQLException e) {
            e.printStackTrace();

            try {
                connection.rollback();
            } catch (SQLException rollbackException) {
                rollbackException.printStackTrace();
            }
        }
    }
}
