package com.rudar.missioncontrol.controllers;

import com.rudar.missioncontrol.controllers.base.BTRController;
import com.rudar.missioncontrol.models.entities.Answer;
import com.rudar.missioncontrol.services.entities.AnswersService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/answers")
public class AnswerController extends BTRController<Answer> {

    private final AnswersService answersService;

    AnswerController(AnswersService answersService){
        super(answersService);
        this.answersService = answersService;
    }

    @GetMapping(params = {"promptGroupId", "reportId"})
    public ResponseEntity<List<Answer>> getByPromptGroup(@RequestParam(required = false) Long promptGroupId,
                                                         @RequestParam(required = false) Long reportId) {
        List<Answer> entities = answersService.getByPromptGroupAndReportId(promptGroupId, reportId);
        return ResponseEntity.ok(entities);
    }

    @PostMapping("/toggleVerified")
    public ResponseEntity<Boolean> toggleVerified(@RequestBody Long id) {
        if(id == null) return ResponseEntity.badRequest().build();
        Boolean success = answersService.toggleVerified(id);
        return ResponseEntity.ok(success);
    }

}
