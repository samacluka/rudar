package com.mine.planning.mappers;

import com.mine.planning.models.entities.Prompt;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.mine.planning.utils.RowMapperUtil.*;

public class PromptRowMapper implements RowMapper<Prompt> {
    @Override
    public Prompt mapRow(ResultSet rs, int rowNum) throws SQLException {
        Prompt prompt = new Prompt();
        prompt.setId(getLong(rs,"id"));
        prompt.setSearchPrompt(getString(rs,"search_prompt"));
        prompt.setLlmPrompt(getString(rs,"llm_prompt"));
        prompt.setOrderNumber(getInt(rs,"order_number"));
        return prompt;
    }
}
