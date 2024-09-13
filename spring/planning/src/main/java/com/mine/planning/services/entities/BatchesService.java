package com.mine.planning.services.entities;

import com.mine.planning.models.entities.Batch;
import com.mine.planning.models.entities.Report;
import com.mine.planning.models.entities.Task;
import com.mine.planning.models.entities.TaskStatus;
import com.mine.planning.models.entities.base.BaseModel;
import com.mine.planning.models.filters.ListQuery;
import com.mine.planning.models.requests.RunBatchRequest;
import com.mine.planning.repositories.BatchesRepository;
import com.mine.planning.repositories.TaskStatusRepository;
import com.mine.planning.services.communication.RabbitMQSender;
import com.mine.planning.services.entities.base.BaseServiceImpl;
import com.mine.planning.utils.JSON;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.HashSet;
import java.util.List;
import java.util.Set;

import static com.mine.planning.utils.StringUtil.leftPad;
import static com.mine.planning.utils.StringUtil.removeWhiteSpace;

@Service
public class BatchesService extends BaseServiceImpl<Batch, BatchesRepository> {

    @Autowired
    RabbitMQSender rabbitMQSender;

    @Autowired
    ReportsService reportsService;

    private static final Logger LOG = LoggerFactory.getLogger(BatchesService.class);
    @Autowired
    private TaskStatusRepository taskStatusRepository;


    public boolean runBatch(RunBatchRequest runBatchRequest){
        List<Report> reports = runBatchRequest.getReports();
        if(runBatchRequest.getReports() != null && !runBatchRequest.getReports().isEmpty()){
            reportsService.save(runBatchRequest.getReports());
            runBatchRequest.setReportIds( runBatchRequest.getReports().stream().map(BaseModel::getId).toList() );
            runBatchRequest.setReports(null);
        }

        Batch batch = new Batch();
        batch.setName(runBatchRequest.getName());
        batch.setStartStepId(runBatchRequest.getStartStepId());
        batch.setEndStepId(runBatchRequest.getEndStepId());
        batch.setRequestJson(JSON.stringify(runBatchRequest));
        batch = save(batch);

        if(runBatchRequest.getReportIds() != null && !runBatchRequest.getReportIds().isEmpty()){
            return runSelected(batch, reports, runBatchRequest.getPromptIds());
        }
        else if(runBatchRequest.getListQuery() != null){
            return runFiltered(batch, runBatchRequest.getListQuery(), runBatchRequest.getPromptIds());
        }
        return false;
    }

    private boolean runSelected(Batch batch, List<Report> reportList, List<Long> promptIds){
        if(promptIds == null || promptIds.isEmpty() || reportList == null || reportList.isEmpty()) return false;
        Set<Report> reports = new HashSet<>(reportList);
        boolean success = true;
        for(Report report : reports){
            try {
                String name = removeWhiteSpace(report.getName());
                name = name.substring(0, 35);
                String celeryTaskId = String.format("B%s-R%s-%s", leftPad(batch.getId()), leftPad(report.getId()), name);

                Task task = new Task();
                task.setBatchId(batch.getId());
                task.setReportId(report.getId());
                task.setTaskStatusId(TaskStatus.QUEUED);
                task.setCeleryTaskId(celeryTaskId);
                rabbitMQSender.processReport(batch, task);
            }
            catch(Exception e){
                LOG.error(e.getMessage());
                success = false;
            }
        }
        return success;
    }

    private boolean runFiltered(Batch batch, ListQuery listQuery, List<Long> promptIds){
        int limit = 50;
        int offset = 0;

        List<Report> reports;
        boolean success = true;
        do {
            listQuery.setLimit(limit);
            listQuery.setOffset(offset);

            reports = reportsService.getJustReport(listQuery);
            success = success && runSelected(batch, reports, promptIds);

            offset += limit;
        } while(!reports.isEmpty() && success);

        return success;
    }

}
