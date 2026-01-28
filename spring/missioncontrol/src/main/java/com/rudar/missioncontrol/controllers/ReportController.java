package com.rudar.missioncontrol.controllers;

import com.rudar.missioncontrol.models.entities.Report;
import com.rudar.missioncontrol.models.filters.ListQuery;
import com.rudar.missioncontrol.models.responses.ListResponse;
import com.rudar.missioncontrol.services.communication.RabbitMQSender;
import com.rudar.missioncontrol.services.entities.ReportsService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.core.io.Resource;
import org.springframework.http.*;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.io.IOException;
import java.util.List;

@RestController
@RequestMapping("/api/reports")
public class ReportController {

    @Autowired
    ReportsService reportsService;

    @Autowired
    RabbitMQSender rabbitMQSender;

    @GetMapping(params = "reportId")
    public ResponseEntity<Report> getReportResults(@RequestParam Long reportId){
        Report report = reportsService.getById(reportId);
        return new ResponseEntity<>(report, HttpStatus.OK);
    }

    @PostMapping("getList")
    public ResponseEntity<ListResponse<Report>> getReportList(@RequestBody ListQuery listQuery){
        ListResponse<Report> res = reportsService.getReportList(listQuery, Boolean.TRUE, Boolean.TRUE);
        if(res != null) {
            return ResponseEntity.ok(res);
        }
        else {
            return ResponseEntity.internalServerError().build();
        }
    }

    @GetMapping("download")
    public ResponseEntity<Resource> downloadFile(@RequestParam("report_id") Long id) {
        try {
            Report report = reportsService.getById(id);
            if(report == null) return ResponseEntity.notFound().build();

            Resource resource = reportsService.loadReportResource(report);
            if(resource == null) return ResponseEntity.notFound().build();

            HttpHeaders headers = new HttpHeaders();
            headers.setContentType(MediaType.APPLICATION_PDF);
            headers.setContentDisposition(ContentDisposition.builder("attachment").filename(report.getName()).build());
            headers.setContentLength(resource.contentLength());

            return ResponseEntity.ok()
                    .headers(headers)
                    .body(resource);
        } catch (IOException e) {
            return ResponseEntity.internalServerError().build();
        }
    }

    @PostMapping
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

    @PostMapping("rescan")
    public ResponseEntity<Void> rescanDrive(){
        rabbitMQSender.rescanDrive();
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
