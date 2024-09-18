package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BaseController;
import com.mine.planning.models.entities.Evaluation;
import com.mine.planning.services.entities.EvaluationsService;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/evaluations")
public class EvaluationController extends BaseController<Evaluation> {

    EvaluationController(EvaluationsService evaluationsService){
        super(evaluationsService);
    }

}
