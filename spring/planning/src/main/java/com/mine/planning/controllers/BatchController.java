package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BaseController;
import com.mine.planning.models.entities.Batch;
import com.mine.planning.models.requests.RunBatchRequest;
import com.mine.planning.services.entities.BatchesService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;

@RestController
@RequestMapping("/api/batches")
public class BatchController extends BaseController<Batch> {

    private final BatchesService batchesService;

    BatchController(BatchesService batchesService){
        super(batchesService);
        this.batchesService = batchesService;
    }

    @PostMapping("/run")
    public ResponseEntity<Boolean> saveAll(@RequestBody RunBatchRequest runBatchRequest) {
        if((runBatchRequest.getReportIds() == null && runBatchRequest.getListQuery() == null) && (runBatchRequest.getStartStepId() == null || runBatchRequest.getEndStepId() == null)) return ResponseEntity.badRequest().build();
        Boolean savedEntities = batchesService.runBatch(runBatchRequest);
        return ResponseEntity.ok(savedEntities);
    }

}
