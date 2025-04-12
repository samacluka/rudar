package com.rudar.missioncontrol.controllers;

import com.rudar.missioncontrol.controllers.base.BaseController;
import com.rudar.missioncontrol.models.entities.Prompt;
import com.rudar.missioncontrol.models.requests.DeletePromptOutputsByReportRequest;
import com.rudar.missioncontrol.services.entities.PromptsService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.function.Supplier;

@RestController
@RequestMapping("/api/prompts")
public class PromptController extends BaseController<Prompt> {

    PromptsService promptsService;

    PromptController(PromptsService promptsService){
        super(promptsService);
        this.promptsService = promptsService;
    }

    @GetMapping(params = {"deleted", "promptGroupId"})
    public ResponseEntity<List<Prompt>> getAllWhereNotDeleted(@RequestParam(required = false) Boolean deleted,
                                                              @RequestParam(required = false) Long promptGroupId) {
        List<Prompt> entities;
        if(deleted == null || !deleted){
            entities = promptsService.findAllNotDeletedWithParameterIds(promptGroupId);
        }
        else {
            entities = promptsService.findAll();
        }
        return ResponseEntity.ok(entities);
    }

    @DeleteMapping("/outputs")
    public ResponseEntity<Boolean> deleteOutputs(@RequestBody DeletePromptOutputsByReportRequest req) {
        if(req.getPromptIds() == null || req.getPromptIds().isEmpty()) return ResponseEntity.badRequest().build();
        Boolean success = promptsService.deletePromptOutputs(req.getReportId(), req.getPromptIds());
        return ResponseEntity.ok(success);
    }

    @Override
    protected Supplier<List<Prompt>> getFindAllNonDeletedMethod(){
        return () -> promptsService.findAllNotDeletedWithParameterIds(null);
    }

}
