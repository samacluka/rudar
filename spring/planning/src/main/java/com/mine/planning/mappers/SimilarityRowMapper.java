package com.mine.planning.mappers;

import com.mine.planning.models.entities.Block;
import com.mine.planning.models.entities.Prompt;
import com.mine.planning.models.entities.Similarity;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

public class SimilarityRowMapper implements RowMapper<Similarity> {
    @Override
    public Similarity mapRow(ResultSet rs, int rowNum) throws SQLException {
        Similarity similarity = new Similarity();
        similarity.setId(rs.getLong("similarity_id"));
        similarity.setPromptId(rs.getLong("prompt_id"));
        similarity.setPromptText(rs.getString("prompt_text"));
        similarity.setHash(rs.getString("hash"));
        similarity.setRelatedness(rs.getDouble("relatedness"));

        Block block = new Block();
        block.setId(rs.getLong("block_id"));
        block.setPageNum(rs.getInt("page_number"));
        block.setText(rs.getString("text"));

        similarity.setBlock(block);

        Prompt prompt = new Prompt();
        prompt.setId(rs.getLong("prompt_id"));
        prompt.setOrderNum(rs.getInt("order_number"));

        similarity.setPrompt(prompt);

        return similarity;
    }
}
