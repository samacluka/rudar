package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BTRController;
import com.mine.planning.models.entities.Task;
import com.mine.planning.services.entities.TasksService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/tasks")
public class TaskController extends BTRController<Task> {

    private final TasksService tasksService;

    TaskController(TasksService tasksService){
        super(tasksService);
        this.tasksService = tasksService;
    }

    @PostMapping("/toggleReviewed")
    public ResponseEntity<Boolean> toggleVerified(@RequestBody Long id) {
        if(id == null) return ResponseEntity.badRequest().build();
        Boolean success = tasksService.toggleVerified(id);
        return ResponseEntity.ok(success);
    }

}
