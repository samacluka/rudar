package com.mine.planning.mappers;

import com.mine.planning.models.entities.Prompt;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

public class PromptRowMapper implements RowMapper<Prompt> {
    @Override
    public Prompt mapRow(ResultSet rs, int rowNum) throws SQLException {
        Prompt prompt = new Prompt();
        prompt.setId(rs.getLong("id"));
        prompt.setSearchPrompt(rs.getString("search_prompt"));
        prompt.setLlmPrompt(rs.getString("llm_prompt"));
        prompt.setOrderNum(rs.getInt("order_number"));
        prompt.setLlmOutputFormat(rs.getString("llm_output_format"));
        return prompt;
    }
}
