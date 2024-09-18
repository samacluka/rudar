package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BaseController;
import com.mine.planning.models.entities.Prompt;
import com.mine.planning.services.entities.PromptsService;
import com.mine.planning.services.entities.ReportsService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;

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

}
