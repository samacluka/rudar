package com.mine.planning.mappers;

import com.mine.planning.models.entities.Block;
import com.mine.planning.models.entities.Prompt;
import com.mine.planning.models.entities.Similarity;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.mine.planning.utils.RowMapperUtil.*;

public class SimilarityRowMapper implements RowMapper<Similarity> {
    @Override
    public Similarity mapRow(ResultSet rs, int rowNum) throws SQLException {
        Similarity similarity = new Similarity();
        similarity.setId(getLong(rs,"similarity_id"));
        similarity.setPromptId(getLong(rs,"prompt_id"));
        similarity.setPromptText(getString(rs,"prompt_text"));
        similarity.setHash(getString(rs,"hash"));
        similarity.setRelatedness(getDouble(rs,"relatedness"));

        Block block = new Block();
        block.setId(getLong(rs,"block_id"));
        block.setPageNumber(getInt(rs,"page_number"));
        block.setText(getString(rs,"text"));

        similarity.setBlock(block);

        Prompt prompt = new Prompt();
        prompt.setId(getLong(rs,"prompt_id"));
        prompt.setOrderNumber(getInt(rs,"order_number"));

        similarity.setPrompt(prompt);

        return similarity;
    }
}
