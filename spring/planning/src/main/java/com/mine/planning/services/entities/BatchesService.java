package com.mine.planning.services.entities;

import com.mine.planning.mappers.BatchRowMapper;
import com.mine.planning.mappers.TaskRowMapper;
import com.mine.planning.models.entities.Batch;
import com.mine.planning.models.entities.Report;
import com.mine.planning.models.entities.Task;
import com.mine.planning.models.entities.TaskStatus;
import com.mine.planning.models.entities.base.BaseModel;
import com.mine.planning.models.filters.ListQuery;
import com.mine.planning.models.requests.RunBatchRequest;
import com.mine.planning.models.responses.BatchOverviewResponse;
import com.mine.planning.models.responses.ListResponse;
import com.mine.planning.repositories.BatchesRepository;
import com.mine.planning.services.communication.RabbitMQSender;
import com.mine.planning.services.entities.base.BaseServiceImpl;
import com.mine.planning.utils.JSON;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.namedparam.NamedParameterJdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.*;

import static com.mine.planning.utils.RowMapperUtil.getInt;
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

    public boolean cancelBatch(long batchId){
        try {
            db.update("UPDATE batches SET cancelled_at = CURRENT_TIMESTAMP WHERE id = ? AND cancelled_at IS NULL", batchId);
            db.update("UPDATE tasks SET cancelled_at = CURRENT_TIMESTAMP, task_status_id = ? WHERE batch_id = ? AND cancelled_at IS NULL AND task_status_id IN (?, ?)", TaskStatus.CANCELLED, batchId, TaskStatus.QUEUED, TaskStatus.EXECUTING);
            return true;
        } catch(DataAccessException e){
            LOG.error(e.getMessage());
            return false;
        }
    }

    public boolean cancelTasks(List<Long> taskIds){
        int cnt = 0;
        try {
            Map<String, Object> queryParams = new HashMap<>();
            queryParams.put("taskIds", taskIds);
            queryParams.put("cancelled", TaskStatus.CANCELLED);
            queryParams.put("taskStatusIds", Arrays.asList(TaskStatus.QUEUED, TaskStatus.EXECUTING));
            NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
            cnt += namedParameterJdbcTemplate.update("UPDATE tasks SET cancelled_at = CURRENT_TIMESTAMP, task_status_id = :cancelled WHERE id IN (:taskIds) AND cancelled_at IS NULL AND task_status_id IN (:taskStatusIds)", queryParams);
        } catch(DataAccessException e){
            LOG.error(e.getMessage());
        }
        return cnt >= 0;
    }

    public BatchOverviewResponse getBatchOverview(long batchId, Integer limit, Integer offset){
        BatchOverviewResponse batchOverviewResponse = getBatchOverviewDetails(batchId);
        batchOverviewResponse.setTasks( getTasks(batchId, limit, offset) );
        return batchOverviewResponse;
    }

    private ListResponse<Task> getTasks(long batchId, Integer limit, Integer offset){
        Map<String, Object> queryParams = new HashMap<>();
        limit = limit != null ? limit : 250;
        offset = offset != null ? offset : 0;

        try {
            String countSQL = """
                    SELECT COUNT(t.id)
                    FROM tasks t
                    WHERE t.deleted_at IS NULL AND t.batch_id = ?
                    """;

            String sql = """
                    SELECT
                    	t.*,
                    	r.name AS report_name,
                    	ts.name as task_status_name
                    FROM tasks t
                    LEFT JOIN reports r ON t.report_id = r.id
                    LEFT JOIN task_statuses ts ON t.task_status_id = ts.id
                    WHERE t.deleted_at IS NULL AND t.batch_id = ?
                    LIMIT ?
                    OFFSET ?
                    """;

            Integer count = db.queryForObject(countSQL, Integer.class, batchId);
            List<Task> tasks = db.query(sql, new TaskRowMapper(), batchId, limit, offset);;
            return new ListResponse<>(tasks, count);
        }  catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return new ListResponse<>();
        }
    }

    private BatchOverviewResponse getBatchOverviewDetails(long batchId){
        Map<String, Object> queryParams = new HashMap<>();
        queryParams.put("critical", TaskStatus.CRITICAL_FAILURE);
        queryParams.put("general", TaskStatus.GENERAL_FAILURE);
        queryParams.put("cancelled", TaskStatus.CANCELLED);
        queryParams.put("completed", TaskStatus.COMPLETED);
        queryParams.put("queued", TaskStatus.QUEUED);
        queryParams.put("executing", TaskStatus.EXECUTING);
        queryParams.put("batchId", batchId);

        try {
            String sql = """
                    SELECT
                        b.*,
                    	COUNT(DISTINCT tf.id) AS failed,
                    	COUNT(DISTINCT tcn.id) AS cancelled,
                    	COUNT(DISTINCT tc.id) AS completed,
                    	COUNT(DISTINCT tr.id) AS remaining,
                    	COUNT(DISTINCT t.id) AS total
                    FROM batches b
                    LEFT JOIN tasks t ON t.batch_id = b.id AND t.deleted_at IS NULL
                    LEFT JOIN tasks tf ON tf.batch_id = b.id AND tf.deleted_at IS NULL AND tf.task_status_id IN (:critical, :general)
                    LEFT JOIN tasks tcn ON tcn.batch_id = b.id AND tcn.deleted_at IS NULL AND tcn.task_status_id = :cancelled
                    LEFT JOIN tasks tc ON tc.batch_id = b.id AND tc.deleted_at IS NULL AND tc.task_status_id = :completed
                    LEFT JOIN tasks tr ON tr.batch_id = b.id AND tr.deleted_at IS NULL AND tr.task_status_id IN (:queued, :executing)
                    WHERE b.id = :batchId
                    GROUP BY b.id
                    """;

            NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
            return namedParameterJdbcTemplate.queryForObject(sql, queryParams, (rs, rowNum) -> {
                BatchOverviewResponse batchOverviewResponse = new BatchOverviewResponse();
                batchOverviewResponse.setFailed(getInt(rs, "failed"));
                batchOverviewResponse.setCancelled(getInt(rs, "cancelled"));
                batchOverviewResponse.setCompleted(getInt(rs, "completed"));
                batchOverviewResponse.setRemaining(getInt(rs, "remaining"));
                batchOverviewResponse.setTotal(getInt(rs, "total"));

                Batch batch = (new BatchRowMapper()).mapRow(rs, rowNum);
                batchOverviewResponse.setBatch(batch);

                return batchOverviewResponse;
            });
        }  catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return new BatchOverviewResponse();
        }
    }

    public ListResponse<Batch> getAllBatches(Integer limit, Integer offset){
        Map<String, Object> queryParams = new HashMap<>();
        queryParams.put("limit", limit != null ? limit : 250);
        queryParams.put("offset", offset != null ? offset : 0);

        try {
            String countSQL = """
                    SELECT COUNT(b.id)
                    FROM batches b
                    WHERE b.deleted_at IS NULL
                    """;

            String listDataSQL = """
                    SELECT b.*
                    FROM batches b
                    WHERE b.deleted_at IS NULL
                    GROUP BY b.id
                    ORDER BY b.id DESC
                    LIMIT :limit
                    OFFSET :offset
                    """;

            NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
            List<Batch> batches = namedParameterJdbcTemplate.query(listDataSQL, queryParams, new BatchRowMapper());
            Integer totalCount = namedParameterJdbcTemplate.queryForObject(countSQL, new HashMap<>(), Integer.class);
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

        boolean success = false;
        if(runBatchRequest.getReportIds() != null && !runBatchRequest.getReportIds().isEmpty()){
            success = runSelected(batch, reports);
        }
        else if(runBatchRequest.getListQuery() != null){
            success = runFiltered(batch, runBatchRequest.getListQuery());
        }

        if(success) return batch;
        else return null;
    }

    private boolean runSelected(Batch batch, List<Report> reportList){
        if(batch == null || reportList == null || reportList.isEmpty()) return true;
        Set<Report> reports = new HashSet<>(reportList);
        List<Task> tasks = new ArrayList<>();
        boolean success = true;
        for(Report report : reports){
            try {
                Task task = new Task();
                task.setBatchId(batch.getId());
                task.setReportId(report.getId());
                task.setTaskStatusId(TaskStatus.QUEUED);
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

    private boolean runFiltered(Batch batch, ListQuery listQuery){
        int limit = 50;
        int offset = 0;

        List<Report> reports;
        boolean success = true;
        do {
            listQuery.setLimit(limit);
            listQuery.setOffset(offset);

            reports = reportsService.getJustReport(listQuery);
            success = success && runSelected(batch, reports);

            offset += limit;
        } while(!reports.isEmpty() && success);

        return success;
    }

}
