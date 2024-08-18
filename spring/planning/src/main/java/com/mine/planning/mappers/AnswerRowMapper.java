package com.mine.planning.mappers;

import com.mine.planning.models.entities.Answer;
import com.mine.planning.models.entities.Prompt;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.mine.planning.utils.RowMapperUtil.*;

public class AnswerRowMapper implements RowMapper<Answer> {
    @Override
    public Answer mapRow(ResultSet rs, int rowNum) throws SQLException {
        Answer answer = new Answer();
        answer.setId(getLong(rs,"id"));
        answer.setPromptId(getLong(rs,"prompt_id"));
        answer.setPromptText(getString(rs,"prompt_text"));
        answer.setAnswer(getString(rs,"answer"));

        Prompt prompt = new Prompt();
        prompt.setId(getLong(rs,"prompt_id"));
        prompt.setOrderNumber(getInt(rs,"order_number"));

        answer.setPrompt(prompt);

        return answer;
    }
}
