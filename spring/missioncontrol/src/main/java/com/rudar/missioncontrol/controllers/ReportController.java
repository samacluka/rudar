package com.rudar.missioncontrol.controllers;

import com.rudar.missioncontrol.config.AppProperties;
import com.rudar.missioncontrol.models.entities.Report;
import com.rudar.missioncontrol.models.filters.AgFilterModel;
import com.rudar.missioncontrol.models.filters.AgSortModel;
import com.rudar.missioncontrol.models.filters.ListQuery;
import com.rudar.missioncontrol.models.responses.ListResponse;
import com.rudar.missioncontrol.services.communication.RabbitMQSender;
import com.rudar.missioncontrol.services.entities.ReportsService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.*;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/reports")
public class ReportController {

    @Autowired
    AppProperties appProperties;

    @Autowired
    ReportsService reportsService;

    @Autowired
    RabbitMQSender rabbitMQSender;

    @GetMapping(params = "reportId")
    public ResponseEntity<Report> getReportResults(@RequestParam Long reportId){
        Report report = reportsService.getById(reportId);
        return new ResponseEntity<>(report, HttpStatus.OK);
    }

    @GetMapping(params = {"limit", "offset"})
    public ResponseEntity<ListResponse<Report>> getReportList(@RequestParam(defaultValue = "50") Integer limit, @RequestParam(defaultValue = "0") Integer offset){
        return this.getReportList(null, null, limit, offset);
    }

    @GetMapping(params = {"filterModels", "limit", "offset"})
    public ResponseEntity<ListResponse<Report>> getReportList(@RequestParam(required = false) Map<String, AgFilterModel> filterModels, @RequestParam(defaultValue = "50") Integer limit, @RequestParam(defaultValue = "0") Integer offset){
        return this.getReportList(filterModels, null, limit, offset);
    }

    @GetMapping(params = {"sortModels", "limit", "offset"})
    public ResponseEntity<ListResponse<Report>> getReportList(@RequestParam(required = false) List<AgSortModel> sortModels, @RequestParam(defaultValue = "50") Integer limit, @RequestParam(defaultValue = "0") Integer offset){
        return this.getReportList(null, sortModels, limit, offset);
    }

    @GetMapping(params = {"filterModels", "sortModels", "limit", "offset"})
    public ResponseEntity<ListResponse<Report>> getReportList(
            @RequestParam(required = false) Map<String, AgFilterModel> filterModels,
            @RequestParam(required = false) List<AgSortModel> sortModels,
            @RequestParam(defaultValue = "50") Integer limit,
            @RequestParam(defaultValue = "0") Integer offset
    ){
        ListQuery listQuery = new ListQuery(filterModels, sortModels, limit, offset);
        ListResponse<Report> res = reportsService.getReportList(listQuery, Boolean.TRUE, Boolean.TRUE);
        if(res != null) {
            return ResponseEntity.ok(res);
        }
        else {
            return ResponseEntity.internalServerError().build();
        }
    }

    @GetMapping("download")
    public ResponseEntity<byte[]> downloadFile(@RequestParam("report_id") Long id) {
        if(appProperties.getFileStorageLocation() == null) return ResponseEntity.badRequest().build();

        Report report = reportsService.downloadPDF(id);
        if(report == null) return ResponseEntity.notFound().build();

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
        if(appProperties.getFileStorageLocation() == null) return ResponseEntity.badRequest().build();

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
