package com.mine.planning.mappers;

import com.mine.planning.models.entities.Block;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.mine.planning.utils.RowMapperUtil.*;

public class BlockRowMapper implements RowMapper<Block> {
    @Override
    public Block mapRow(ResultSet rs, int rowNum) throws SQLException {
        Block block = new Block();
        block.setId(getLong(rs,"id"));
        block.setReportId(getLong(rs,"report_id"));
        block.setPageNumber(getInt(rs,"page_number"));
        block.setText(getString(rs,"text"));
        block.setHash(getString(rs,"hash"));
        block.setHasEmbedding(getBoolean(rs,"has_embedding"));

        return block;
    }
}
