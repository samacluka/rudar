package com.mine.planning.mappers;

import com.mine.planning.models.entities.Batch;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.mine.planning.utils.RowMapperUtil.*;

public class BatchRowMapper implements RowMapper<Batch> {
    @Override
    public Batch mapRow(ResultSet rs, int rowNum) throws SQLException {
        Batch batch = new Batch();
        batch.setId(getLong(rs,"id"));
        batch.setName(getString(rs,"name"));
        batch.setCeleryTaskId(getString(rs,"celery_task_id"));
        batch.setStartStepId(getInt(rs,"start_step_id"));
        batch.setEndStepId(getInt(rs,"end_step_id"));

        return batch;
    }
}
