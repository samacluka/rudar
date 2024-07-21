package com.mine.planning.controllers;

import com.mine.planning.models.Report;
import com.mine.planning.models.responses.ReportListResponse;
import com.mine.planning.services.ReportsService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.core.io.FileSystemResource;
import org.springframework.core.io.Resource;
import org.springframework.http.*;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.io.*;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.List;

@RestController
@RequestMapping("/api/reports")
public class ReportController {

    @Autowired
    ReportsService reportsService;

    @Value("${storage.local.directory}")
    private String DIRECTORY;

    @GetMapping("process_all_pdfs")
    public void processAllPDFs(){
        reportsService.processAllPDFs();
    }

    @GetMapping
    public ResponseEntity<ReportListResponse> getReportList(@RequestParam("query") String query, @RequestParam("limit") Integer limit, @RequestParam("offset") Integer offset){
        ReportListResponse res = reportsService.getReportList(query, limit, offset);
        if(res != null) {
            return new ResponseEntity<>(res, HttpStatus.OK);
        }
        else {
            return new ResponseEntity<>(HttpStatus.INTERNAL_SERVER_ERROR);
        }
    }

    @PostMapping("/exists")
    public ResponseEntity<List<Report>> getReportList(@RequestBody List<String> names){
        List<Report> reports = reportsService.getByNames(names);
        return new ResponseEntity<>(reports, HttpStatus.OK);
    }

    @GetMapping("/download")
    public ResponseEntity<Resource> downloadFile(@RequestParam("report_id") Long id) throws IOException {
        // get report
        Report report = reportsService.getById(id);
        if(report == null) return ResponseEntity.notFound().build();

        // Load file as Resource
        Path filePath = Paths.get(DIRECTORY).resolve(report.getName());
        Resource resource = new FileSystemResource(filePath);
        if (!resource.exists()) return ResponseEntity.notFound().build();

        // Set content type as PDF
        HttpHeaders headers = new HttpHeaders();
        headers.setContentType(MediaType.APPLICATION_PDF);
        headers.setContentDisposition(ContentDisposition.builder("attachment").filename(resource.getFilename()).build());
        headers.setContentLength(resource.contentLength());

        return ResponseEntity.ok()
                .headers(headers)
                .body(resource);
    }

    @PostMapping("upload")
    public void uploadPDFs(@RequestParam("pdfs") List<MultipartFile> pdfs) {
        reportsService.processUploadedPDFs(pdfs);
    }

    @DeleteMapping
    public ResponseEntity<Void> deleteReports(@RequestBody List<Long> ids) {
        for(Long id : ids) {
            reportsService.deleteById(id, Boolean.FALSE);
        }
        return new ResponseEntity<>(HttpStatus.OK);
    }
}
