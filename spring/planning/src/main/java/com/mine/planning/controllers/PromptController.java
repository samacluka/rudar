package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BaseController;
import com.mine.planning.models.entities.Prompt;
import com.mine.planning.models.entities.Report;
import com.mine.planning.models.requests.RunPromptRequest;
import com.mine.planning.services.entities.PromptsService;
import com.mine.planning.services.entities.ReportsService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.*;

@RestController
@RequestMapping("/api/prompts")
public class PromptController extends BaseController<Prompt> {

    PromptsService promptsService;
    ReportsService reportsService;

    PromptController(PromptsService promptsService, ReportsService reportsService){
        super(promptsService);
        this.promptsService = promptsService;
        this.reportsService = reportsService;
    }

    @Override
    @GetMapping
    public ResponseEntity<List<Prompt>> getAllWhereNotDeleted() {
        List<Prompt> entities = promptsService.findAllNotDeletedWithParameterIds();
        return ResponseEntity.ok(entities);
    }

    @PostMapping("run")
    public ResponseEntity<List<Report>> run(@RequestBody RunPromptRequest request){
        if(request.getPromptIds() == null || request.getPromptIds().isEmpty() || request.getReports() == null || request.getReports().isEmpty()){
            return ResponseEntity.badRequest().build();
        }

        List<Report> reports = reportsService.save(request.getReports());
        boolean success = promptsService.run(request.getPromptIds(), reports.stream().map(Report::getId).toList());
        if(success){
            return ResponseEntity.ok().body(reports);
        }
        else {
            return ResponseEntity.internalServerError().build();
        }
    }

    @PostMapping("run/all")
    public ResponseEntity<Void> runAll(@RequestBody RunPromptRequest request){
        if(request.getPromptIds() == null || request.getPromptIds().isEmpty() || request.getListQuery() == null){
            return ResponseEntity.badRequest().build();
        }

        try {
            promptsService.runAll(request.getPromptIds(), request.getListQuery());
            return ResponseEntity.ok().build();
        } catch (Exception e){
            return ResponseEntity.internalServerError().build();
        }
    }
}
