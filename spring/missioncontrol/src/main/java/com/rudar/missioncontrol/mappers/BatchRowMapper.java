package com.rudar.missioncontrol.mappers;

import com.rudar.missioncontrol.models.entities.Batch;
import org.springframework.jdbc.core.RowMapper;
import org.springframework.lang.NonNull;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.rudar.missioncontrol.utils.RowMapperUtil.*;

public class BatchRowMapper implements RowMapper<Batch> {
    @Override
    public Batch mapRow(@NonNull ResultSet rs, int rowNum) throws SQLException {
        Batch batch = new Batch();
        batch.setId(getLong(rs,"id"));
        batch.setCancelledAt(getLocalDateTime(rs,"cancelled_at"));
        batch.setName(getString(rs,"name"));
        batch.setRequestJson(getString(rs,"request_json"));
        batch.setStartStepId(getInt(rs,"start_step_id"));
        batch.setEndStepId(getInt(rs,"end_step_id"));

        return batch;
    }
}
