package com.mine.planning.controllers;

import com.mine.planning.config.AppProperties;
import com.mine.planning.controllers.base.BaseController;
import com.mine.planning.models.entities.Batch;
import com.mine.planning.models.requests.RunBatchRequest;
import com.mine.planning.models.responses.BatchOverviewResponse;
import com.mine.planning.models.responses.ListResponse;
import com.mine.planning.services.entities.BatchesService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/batches")
public class BatchController extends BaseController<Batch> {

    private final BatchesService batchesService;
    private final AppProperties appProperties;

    BatchController(BatchesService batchesService, AppProperties appProperties){
        super(batchesService);
        this.batchesService = batchesService;
        this.appProperties = appProperties;
    }

    @GetMapping("/paginate")
    public ResponseEntity<ListResponse<Batch>> getAllBatches(@RequestParam Integer limit, @RequestParam Integer offset){
        return ResponseEntity.ok( batchesService.getAllBatches(limit, offset) );
    }

    @GetMapping("/overview")
    public ResponseEntity<BatchOverviewResponse> getOverview(@RequestParam Integer batchId, @RequestParam Integer limit, @RequestParam Integer offset){
        return ResponseEntity.ok( batchesService.getBatchOverview(batchId, limit, offset) );
    }

    @PostMapping("/run")
    public ResponseEntity<Batch> ruBatches(@RequestBody RunBatchRequest runBatchRequest) {
        if(!validBatchRun(runBatchRequest)) return ResponseEntity.badRequest().build();
        Batch batch = batchesService.runBatch(runBatchRequest);
        return ResponseEntity.ok(batch);
    }

    @PostMapping("/cancel")
    public ResponseEntity<Boolean> cancelBatch(@RequestBody Long batchId) {
        if(batchId == null) return ResponseEntity.badRequest().build();
        Boolean success = batchesService.cancelBatch(batchId);
        return ResponseEntity.ok(success);
    }

    @PostMapping("/cancel/tasks")
    public ResponseEntity<Boolean> cancelTasks(@RequestBody List<Long> taskIds) {
        if(taskIds == null || taskIds.isEmpty()) return ResponseEntity.badRequest().build();
        Boolean success = batchesService.cancelTasks(taskIds);
        return ResponseEntity.ok(success);
    }

    private boolean validBatchRun(RunBatchRequest runBatchRequest){
        if(runBatchRequest.getReports() == null && runBatchRequest.getListQuery() == null) return false;
        if(runBatchRequest.getStartStepId() == null || runBatchRequest.getEndStepId() == null) return false;

        Map<Integer, Boolean> allowedSteps = appProperties.getAllowedSteps();

        boolean allStepsAllowed = true;
        for(int i = runBatchRequest.getStartStepId(); i <= runBatchRequest.getEndStepId(); i++){
            allStepsAllowed = allStepsAllowed && allowedSteps.get(i);
        }
        return allStepsAllowed;
    }
}
