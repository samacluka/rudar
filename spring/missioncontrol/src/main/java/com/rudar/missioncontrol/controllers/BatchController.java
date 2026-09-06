package com.rudar.missioncontrol.controllers;

import com.rudar.missioncontrol.controllers.base.BaseController;
import com.rudar.missioncontrol.models.entities.Batch;
import com.rudar.missioncontrol.models.entities.Step;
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

import static com.rudar.missioncontrol.models.misc.Worker.ANY_WORKER;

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

    private boolean validBatchRun(RunBatchRequest req){
        if(req.getReportIds() == null || req.getReportIds().isEmpty()) return false;

        if(req.getStartStepId() == null
                || req.getEndStepId() == null
                || req.getStartStepId() > req.getEndStepId()) return false;

        if((req.getPromptIds() == null || req.getPromptIds().isEmpty())
                && req.getStartStepId() <= Step.ANSWERS_EXTRACTION
                && req.getEndStepId() >= Step.ANSWERS_EXTRACTION) return false;

        if(req.getWorkerName() == null) return false;

        // Allow "any_worker" as a special value
        if (ANY_WORKER.equals(req.getWorkerName())) {
            return req.getStartStepId() >= Step.REPORT_DISSECTION && req.getEndStepId() <= Step.EXPRESSION_EVALUATION;
        }

        List<Worker> workers = rabbitMQQueueService.getAllWorkers();
        Worker worker = workers.stream().filter(w -> w.getName().equals(req.getWorkerName())).findFirst().orElse(null);
        if(worker == null) return false;

        Map<Integer, Boolean> allowedSteps = worker.getAllowedSteps();
        boolean validSteps = true;
        for(Map.Entry<Integer, Boolean> stepAllowed : allowedSteps.entrySet()){
            if(stepAllowed.getKey() >= req.getStartStepId() && stepAllowed.getKey() <= req.getEndStepId()){
                validSteps = validSteps && stepAllowed.getValue();
            }
        }

        return true;
    }
}
