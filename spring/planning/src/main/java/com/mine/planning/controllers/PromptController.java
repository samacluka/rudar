package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BaseController;
import com.mine.planning.models.entities.Prompt;
import com.mine.planning.services.entities.PromptsService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.*;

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
        List<Prompt> entities = promptsService.findAllOrderedAndNotDeleted();
        return ResponseEntity.ok(entities);
    }

    @Override
    @PostMapping
    public ResponseEntity<List<Prompt>> saveAll(@RequestBody List<Prompt> prompts) {
        if(prompts == null || prompts.isEmpty()) return ResponseEntity.badRequest().build();
        List<Prompt> oldPrompts = promptsService.findByIdIn(prompts.stream().map(Prompt::getId).toList());
        List<Prompt> newPrompts = promptsService.save(prompts);
        Boolean successfullyGeneratedEmbeddings = promptsService.generatePromptEmbeddings(newPrompts, oldPrompts);
        if(successfullyGeneratedEmbeddings && newPrompts != null && !newPrompts.isEmpty()){
            return ResponseEntity.ok(newPrompts);
        }
        else {
            return ResponseEntity.internalServerError().build();
        }
    }
}
