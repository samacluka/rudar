package com.rudar.missioncontrol.controllers;

import com.rudar.missioncontrol.controllers.base.BaseController;
import com.rudar.missioncontrol.models.entities.Batch;
import com.rudar.missioncontrol.models.misc.Worker;
import com.rudar.missioncontrol.models.requests.RunBatchRequest;
import com.rudar.missioncontrol.models.responses.BatchOverviewResponse;
import com.rudar.missioncontrol.models.responses.ListResponse;
import com.rudar.missioncontrol.services.communication.RabbitMQQueueService;
import com.rudar.missioncontrol.services.entities.BatchesService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/batches")
public class BatchController extends BaseController<Batch> {

    private final BatchesService batchesService;
    private final RabbitMQQueueService rabbitMQQueueService;

    BatchController(BatchesService batchesService, RabbitMQQueueService rabbitMQQueueService){
        super(batchesService);
        this.batchesService = batchesService;
        this.rabbitMQQueueService = rabbitMQQueueService;
    }

    @GetMapping(params = {"limit", "offset"})
    public ResponseEntity<ListResponse<Batch>> getAllBatches(@RequestParam(defaultValue = "50") Integer limit,
                                                             @RequestParam(defaultValue = "0") Integer offset){
        return ResponseEntity.ok( batchesService.getAllBatches(limit, offset) );
    }

    @GetMapping(path = "/overview", params = {"batchId", "limit", "offset"})
    public ResponseEntity<BatchOverviewResponse> getOverview(@RequestParam Integer batchId,
                                                             @RequestParam(defaultValue = "50") Integer limit,
                                                             @RequestParam(defaultValue = "0") Integer offset){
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
        if(runBatchRequest.getWorkerName() == null) return false;

        List<Worker> workers = rabbitMQQueueService.getAllWorkers();
        Worker worker = workers.stream().filter(w -> w.getName().equals(runBatchRequest.getWorkerName())).findFirst().orElse(null);
        if(worker == null) return false;

        Map<Integer, Boolean> allowedSteps = worker.getAllowedSteps();
        boolean validSteps = true;
        for(Map.Entry<Integer, Boolean> stepAllowed : allowedSteps.entrySet()){
            if(stepAllowed.getKey() >= runBatchRequest.getStartStepId() && stepAllowed.getKey() <= runBatchRequest.getEndStepId()){
                validSteps = validSteps && stepAllowed.getValue();
            }
        }

        return true;
    }
}
