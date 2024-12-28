package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BTRController;
import com.mine.planning.models.entities.Answer;
import com.mine.planning.models.entities.Prompt;
import com.mine.planning.services.entities.AnswersService;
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

    @GetMapping("/byPromptGroupAndReportId/{promptGroupId}/{reportId}")
    public ResponseEntity<List<Answer>> getByPromptGroup(@PathVariable Long promptGroupId, @PathVariable Long reportId) {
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
