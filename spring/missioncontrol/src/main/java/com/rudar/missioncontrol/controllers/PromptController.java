package com.rudar.missioncontrol.controllers;

import com.rudar.missioncontrol.controllers.base.BaseController;
import com.rudar.missioncontrol.models.entities.Prompt;
import com.rudar.missioncontrol.models.requests.DeletePromptOutputsByReportRequest;
import com.rudar.missioncontrol.services.entities.PromptsService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/prompts")
public class PromptController extends BaseController<Prompt> {

    PromptsService promptsService;

    PromptController(PromptsService promptsService){
        super(promptsService);
        this.promptsService = promptsService;
    }

    @Override
    @GetMapping
    public ResponseEntity<List<Prompt>> getAllWhereNotDeleted() {
        List<Prompt> entities = promptsService.findAllNotDeletedWithParameterIds(null);
        return ResponseEntity.ok(entities);
    }

    @GetMapping("/byPromptGroup/{promptGroupId}")
    public ResponseEntity<List<Prompt>> getByPromptGroup(@PathVariable Long promptGroupId) {
        List<Prompt> entities = promptsService.findAllNotDeletedWithParameterIds(promptGroupId);
        return ResponseEntity.ok(entities);
    }

    @DeleteMapping("/outputsByReport")
    public ResponseEntity<Boolean> deleteOutputsByReport(@RequestBody DeletePromptOutputsByReportRequest req) {
        if(req.getReportId() == null || req.getPromptId() == null) return ResponseEntity.badRequest().build();
        Boolean success = promptsService.deletePromptOutputsByReport(req.getReportId(), req.getPromptId());
        return ResponseEntity.ok(success);
    }

    @DeleteMapping("/outputs")
    public ResponseEntity<Boolean> deleteOutputs(@RequestBody List<Long> promptIds) {
        if(promptIds == null || promptIds.isEmpty()) return ResponseEntity.badRequest().build();
        Boolean success = promptsService.deletePromptOutputs(promptIds);
        return ResponseEntity.ok(success);
    }

}
