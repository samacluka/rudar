package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BaseController;
import com.mine.planning.models.entities.PromptGroup;
import com.mine.planning.services.entities.PromptGroupsService;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/promptGroups")
public class PromptGroupController extends BaseController<PromptGroup> {

    PromptGroupController(PromptGroupsService promptGroupsService){
        super(promptGroupsService);
    }

}
