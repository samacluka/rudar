package com.mine.planning.mappers;

import com.mine.planning.models.entities.Similarity;
import com.mine.planning.models.entities.Block;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.mine.planning.utils.RowMapperUtil.*;

public class SimilarityRowMapper implements RowMapper<Similarity> {
    @Override
    public Similarity mapRow(ResultSet rs, int rowNum) throws SQLException {
        Similarity similarity = new Similarity();
        similarity.setId(getLong(rs,"id"));
        similarity.setReportId(getLong(rs, "report_id"));
        similarity.setBlockId(getLong(rs, "block_id"));
        similarity.setPromptId(getLong(rs, "prompt_id"));
        similarity.setPromptText(getString(rs, "prompt_text"));
        similarity.setHash(getString(rs, "hash"));
        similarity.setRelatedness(getDouble(rs, "relatedness"));

        try {
            Block block = new Block();
            block.setId(getLong(rs, "block_id"));
            block.setReportId(getLong(rs, "report_id"));
            block.setPageNumber(getInt(rs, "block_page_number"));
            block.setText(getString(rs, "block_text"));
            block.setHash(getString(rs, "block_hash"));

            similarity.setBlock(block);
        } catch (Exception e){
            similarity.setBlock(null);
        }

        return similarity;
    }
}
