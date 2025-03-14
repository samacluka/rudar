package com.rudar.missioncontrol.controllers;

import com.rudar.missioncontrol.controllers.base.BaseController;
import com.rudar.missioncontrol.models.entities.PromptGroup;
import com.rudar.missioncontrol.services.entities.PromptGroupsService;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/promptGroups")
public class PromptGroupController extends BaseController<PromptGroup> {

    PromptGroupController(PromptGroupsService promptGroupsService){
        super(promptGroupsService);
    }

}
