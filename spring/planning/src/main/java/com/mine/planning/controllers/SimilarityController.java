package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BTRController;
import com.mine.planning.models.entities.Similarity;
import com.mine.planning.services.entities.*;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/similarities")
public class SimilarityController extends BTRController<Similarity> {

    SimilaritiesService similaritiesService;

    SimilarityController(SimilaritiesService similaritiesService){
        super(similaritiesService);
        this.similaritiesService = similaritiesService;
    }

}
