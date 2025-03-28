package com.rudar.missioncontrol.mappers;

import com.rudar.missioncontrol.models.entities.Block;
import org.springframework.jdbc.core.RowMapper;
import org.springframework.lang.NonNull;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.rudar.missioncontrol.utils.RowMapperUtil.*;

public class BlockRowMapper implements RowMapper<Block> {
    @Override
    public Block mapRow(@NonNull ResultSet rs, int rowNum) throws SQLException {
        Block block = new Block();
        block.setId(getLong(rs,"id"));
        block.setReportId(getLong(rs,"report_id"));
        block.setPageNumber(getInt(rs,"page_number"));
        block.setText(getString(rs,"text"));
        block.setHasEmbedding(getBoolean(rs,"has_embedding"));

        return block;
    }
}
