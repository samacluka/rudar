package com.rudar.missioncontrol.controllers;

import com.rudar.missioncontrol.controllers.base.BTRController;
import com.rudar.missioncontrol.models.entities.Task;
import com.rudar.missioncontrol.services.entities.TasksService;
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
        Boolean success = tasksService.toggleReviewed(id);
        return ResponseEntity.ok(success);
    }

}
