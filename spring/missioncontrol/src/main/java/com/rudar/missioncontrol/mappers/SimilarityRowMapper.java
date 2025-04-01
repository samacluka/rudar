package com.rudar.missioncontrol.mappers;

import com.rudar.missioncontrol.models.entities.Block;
import com.rudar.missioncontrol.models.entities.Similarity;
import org.springframework.jdbc.core.RowMapper;
import org.springframework.lang.NonNull;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.rudar.missioncontrol.utils.RowMapperUtil.*;

public class SimilarityRowMapper implements RowMapper<Similarity> {
    @Override
    public Similarity mapRow(@NonNull ResultSet rs, int rowNum) throws SQLException {
        Similarity similarity = new Similarity();
        similarity.setId(getLong(rs,"id"));
        similarity.setReportId(getLong(rs, "report_id"));
        similarity.setBlockId(getLong(rs, "block_id"));
        similarity.setPromptId(getLong(rs, "prompt_id"));
        similarity.setRelatedness(getDouble(rs, "relatedness"));

        try {
            Block block = new Block();
            block.setId(getLong(rs, "block_id"));
            block.setReportId(getLong(rs, "report_id"));
            block.setPageNumber(getInt(rs, "block_page_number"));
            block.setText(getString(rs, "block_text"));

            similarity.setBlock(block);
        } catch (Exception e){
            similarity.setBlock(null);
        }

        return similarity;
    }
}
