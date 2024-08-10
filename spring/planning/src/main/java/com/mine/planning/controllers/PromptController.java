package com.mine.planning.controllers;

import com.mine.planning.models.entities.Prompt;
import com.mine.planning.services.entities.PromptsService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.*;

@RestController
@RequestMapping("/api/prompts")
public class PromptController {

    @Autowired
    PromptsService promptsService;

    @GetMapping
    public ResponseEntity<List<Prompt>> getAllPrompts() {
        List<Prompt> prompts = promptsService.getAllPrompts();
        if(prompts != null) {
            return new ResponseEntity<>(prompts, HttpStatus.OK);
        }
        else {
            return new ResponseEntity<>(HttpStatus.INTERNAL_SERVER_ERROR);
        }
    }

    @PostMapping
    public ResponseEntity<List<Prompt>> savePrompts(@RequestBody List<Prompt> prompts) {
        if(prompts.isEmpty()) return new ResponseEntity<>(Collections.emptyList(), HttpStatus.BAD_REQUEST);
        List<Prompt> oldPrompts = promptsService.getAllPrompts();
        List<Prompt> newPrompts = promptsService.savePrompts(prompts);
        Boolean successfullyGeneratedEmbeddings = promptsService.generatePromptEmbeddings(newPrompts, oldPrompts);
        return new ResponseEntity<>(newPrompts, successfullyGeneratedEmbeddings && newPrompts != null && !newPrompts.isEmpty() ? HttpStatus.OK : HttpStatus.INTERNAL_SERVER_ERROR);
    }

    @DeleteMapping
    public ResponseEntity<Void> deletePrompts(@RequestBody Set<Long> ids) {
        promptsService.deletePrompts(ids);
        return new ResponseEntity<>(HttpStatus.OK);
    }

}
