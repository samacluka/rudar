package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BaseController;
import com.mine.planning.models.entities.Answer;
import com.mine.planning.services.entities.AnswersService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/answers")
public class AnswerController extends BaseController<Answer> {

    private final AnswersService answersService;

    AnswerController(AnswersService answersService){
        super(answersService);
        this.answersService = answersService;
    }

    @PostMapping("/toggleVerified")
    public ResponseEntity<Boolean> toggleVerified(@RequestBody Long id) {
        if(id == null) return ResponseEntity.badRequest().build();
        Boolean success = answersService.toggleVerified(id);
        return ResponseEntity.ok(success);
    }

}
