package com.mine.planning.services.entities;

import com.mine.planning.mappers.BatchRowMapper;
import com.mine.planning.mappers.ReportRowMapper;
import com.mine.planning.models.entities.Batch;
import com.mine.planning.models.entities.Report;
import com.mine.planning.models.entities.Task;
import com.mine.planning.models.entities.TaskStatus;
import com.mine.planning.models.entities.base.BaseModel;
import com.mine.planning.models.filters.ListQuery;
import com.mine.planning.models.filters.QueryConditions;
import com.mine.planning.models.requests.RunBatchRequest;
import com.mine.planning.models.responses.ListResponse;
import com.mine.planning.repositories.BatchesRepository;
import com.mine.planning.repositories.TaskStatusRepository;
import com.mine.planning.repositories.TasksRepository;
import com.mine.planning.services.communication.RabbitMQSender;
import com.mine.planning.services.entities.base.BaseServiceImpl;
import com.mine.planning.utils.JSON;
import com.mine.planning.utils.QueryUtil;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.namedparam.NamedParameterJdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.*;

import static com.mine.planning.utils.StringUtil.leftPad;
import static com.mine.planning.utils.StringUtil.removeWhiteSpace;

@Service
public class BatchesService extends BaseServiceImpl<Batch, BatchesRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(BatchesService.class);

    @Autowired
    JdbcTemplate db;

    @Autowired
    RabbitMQSender rabbitMQSender;

    @Autowired
    ReportsService reportsService;

    @Autowired
    private TasksService tasksService;

    public ListResponse<Batch> getAllBatches(Integer limit, Integer offset){
        Map<String, Object> queryParams = new HashMap<>();
        queryParams.put("limit", limit != null ? limit : 250);
        queryParams.put("offset", offset != null ? offset : 0);

        try {
            String countSQL = """
                    SELECT COUNT(b.id)
                    FROM batches b
                    WHERE b.deleted_at IS NULL
                    LIMIT :limit
                    OFFSET :offset
                    """;

            String listDataSQL = """
                    SELECT b.*
                    FROM batches b
                    WHERE b.deleted_at IS NULL
                    GROUP BY b.id
                    LIMIT :limit
                    OFFSET :offset
                    """;

            NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
            List<Batch> batches = namedParameterJdbcTemplate.query(listDataSQL, queryParams, new BatchRowMapper());
            Integer totalCount = namedParameterJdbcTemplate.queryForObject(countSQL, queryParams, Integer.class);
            return new ListResponse<Batch>(batches, totalCount);
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return new ListResponse<Batch>(Collections.emptyList(), 0);
        }
    }

    public Batch runBatch(RunBatchRequest runBatchRequest){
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

        String name = removeWhiteSpace(runBatchRequest.getName());
        name = name.substring(0, Math.min(43, name.length()));
        batch.setCeleryTaskId(String.format("B%s-%s", leftPad(batch.getId()), name));
        batch = save(batch);

        rabbitMQSender.registerBatch(batch);

        boolean success = false;
        if(runBatchRequest.getReportIds() != null && !runBatchRequest.getReportIds().isEmpty()){
            success = runSelected(batch, reports, runBatchRequest.getPromptIds());
        }
        else if(runBatchRequest.getListQuery() != null){
            success = runFiltered(batch, runBatchRequest.getListQuery(), runBatchRequest.getPromptIds());
        }

        if(success) return batch;
        else return null;
    }

    private boolean runSelected(Batch batch, List<Report> reportList, List<Long> promptIds){
        if(batch == null || promptIds == null || promptIds.isEmpty() || reportList == null || reportList.isEmpty()) return true;
        Set<Report> reports = new HashSet<>(reportList);
        List<Task> tasks = new ArrayList<>();
        boolean success = true;
        for(Report report : reports){
            try {
                String name = removeWhiteSpace(report.getName());
                name = name.substring(0, Math.min(35, name.length()));
                String celeryTaskId = String.format("B%s-R%s-%s", leftPad(batch.getId()), leftPad(report.getId()), name);

                Task task = new Task();
                task.setBatchId(batch.getId());
                task.setReportId(report.getId());
                task.setTaskStatusId(TaskStatus.QUEUED);
                task.setCeleryTaskId(celeryTaskId);
                tasks.add(task);
            }
            catch(Exception e){
                LOG.error(e.getMessage());
                success = false;
            }
        }

        if(success){
            try {
                rabbitMQSender.processReport(batch, tasksService.save(tasks));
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
