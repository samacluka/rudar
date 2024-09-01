package com.mine.planning.controllers;

import com.mine.planning.models.entities.Report;
import com.mine.planning.models.filters.ListQuery;
import com.mine.planning.models.responses.ReportListResponse;
import com.mine.planning.services.entities.ReportsService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.*;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.util.List;

@RestController
@RequestMapping("/api/reports")
public class ReportController {

    @Autowired
    ReportsService reportsService;

    @GetMapping("process_all_pdfs")
    public void processAllPDFs(){
        reportsService.processAllPDFs();
    }

    @GetMapping("download")
    public ResponseEntity<byte[]> downloadFile(@RequestParam("report_id") Long id) {
        Report report = reportsService.downloadPDF(id);
        if(report == null) ResponseEntity.notFound().build();

        // Set content type as PDF
        HttpHeaders headers = new HttpHeaders();
        headers.setContentType(MediaType.APPLICATION_PDF);
        headers.setContentDisposition(ContentDisposition.builder("attachment").filename(report.getName()).build());
        headers.setContentLength(report.getContent().length);

        return ResponseEntity.ok()
                .headers(headers)
                .body(report.getContent());
    }

    @PostMapping
    public ResponseEntity<ReportListResponse> getReportList(@RequestBody ListQuery listQuery){
        ReportListResponse res = reportsService.getReportList(listQuery, Boolean.TRUE, Boolean.TRUE);
        if(res != null) {
            return new ResponseEntity<>(res, HttpStatus.OK);
        }
        else {
            return new ResponseEntity<>(HttpStatus.INTERNAL_SERVER_ERROR);
        }
    }

    @PostMapping("save")
    public ResponseEntity<List<Report>> saveReports(@RequestBody List<Report> reports){
        reports = reportsService.save(reports);
        if(reports != null) {
            return new ResponseEntity<>(reports, HttpStatus.OK);
        }
        else {
            return new ResponseEntity<>(HttpStatus.INTERNAL_SERVER_ERROR);
        }
    }

    @PostMapping("upload")
    public ResponseEntity<String> uploadPDF(@RequestParam("pdf") MultipartFile pdf) {
        String errorMessage = reportsService.processUploadedPDF(pdf);
        if(errorMessage == null) return ResponseEntity.ok().build();
        else return ResponseEntity.unprocessableEntity().body(errorMessage);
    }

    @PostMapping("exists")
    public ResponseEntity<List<Report>> getReportList(@RequestBody List<String> names){
        List<Report> reports = reportsService.getByNames(names);
        return new ResponseEntity<>(reports, HttpStatus.OK);
    }

    @PostMapping("evaluate")
    public ResponseEntity<List<Report>> evaluate(@RequestBody List<Report> reports){
        reports = reportsService.evaluate(reports);
        return new ResponseEntity<>(reports, HttpStatus.OK);
    }

    @PostMapping("evaluate/all")
    public ResponseEntity<Void> evaluate(@RequestBody ListQuery request){
        reportsService.evaluateAll(request);
        return ResponseEntity.ok().build();
    }

    @DeleteMapping
    public ResponseEntity<Void> deleteReports(@RequestBody List<Long> ids) {
        for(Long id : ids) {
            reportsService.deleteById(id, Boolean.FALSE);
        }
        return new ResponseEntity<>(HttpStatus.OK);
    }
}
