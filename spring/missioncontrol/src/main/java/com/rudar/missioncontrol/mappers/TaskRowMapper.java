package com.rudar.missioncontrol.mappers;

import com.rudar.missioncontrol.models.entities.Task;
import org.springframework.jdbc.core.RowMapper;
import org.springframework.lang.NonNull;

import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.HashMap;
import java.util.Map;

import static com.rudar.missioncontrol.utils.RowMapperUtil.*;

public class TaskRowMapper implements RowMapper<Task> {
    @Override
    public Task mapRow(@NonNull ResultSet rs, int rowNum) throws SQLException {
        Task task = new Task();
        task.setId(getLong(rs,"id"));
        task.setCancelledAt(getLocalDateTime(rs,"cancelled_at"));
        task.setBatchId(getLong(rs, "batch_id"));
        task.setReportId(getLong(rs, "report_id"));
        task.setLastCompletedStepId(getLong(rs, "last_completed_step_id"));
        task.setTaskStatusId(getLong(rs, "task_status_id"));
        task.setReviewed(getBoolean(rs,"reviewed"));
        task.setErrorNotes(getString(rs,"error_notes"));
        task.setProcessingMilliseconds(getInt(rs,"processing_milliseconds"));
        task.setProcessingCost(getDouble(rs,"processing_cost"));

        Map<String, Object> properties = new HashMap<>();
        try {
            properties.put("report_name", getString(rs, "report_name"));
            properties.put("task_status_name", getString(rs, "task_status_name"));
        } catch(SQLException e){
            // DNGN
        }
        task.setProperties(properties);

        return task;
    }
}
