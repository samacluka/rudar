package com.mine.planning.mappers;

import com.mine.planning.models.entities.Answer;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.mine.planning.utils.RowMapperUtil.*;

public class AnswerRowMapper implements RowMapper<Answer> {
    @Override
    public Answer mapRow(ResultSet rs, int rowNum) throws SQLException {
        Answer answer = new Answer();
        answer.setId(getLong(rs,"id"));
        answer.setReportId(getLong(rs,"report_id"));
        answer.setPromptId(getLong(rs,"prompt_id"));
        answer.setAnswer(getString(rs,"answer"));
        answer.setVerified(getBoolean(rs,"verified"));

        return answer;
    }
}
