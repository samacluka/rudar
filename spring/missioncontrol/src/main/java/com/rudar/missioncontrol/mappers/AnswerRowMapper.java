package com.rudar.missioncontrol.mappers;

import com.rudar.missioncontrol.models.entities.Answer;
import org.springframework.jdbc.core.RowMapper;
import org.springframework.lang.NonNull;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.rudar.missioncontrol.utils.RowMapperUtil.*;

public class AnswerRowMapper implements RowMapper<Answer> {
    @Override
    public Answer mapRow(@NonNull ResultSet rs, int rowNum) throws SQLException {
        Answer answer = new Answer();
        answer.setId(getLong(rs,"id"));
        answer.setReportId(getLong(rs,"report_id"));
        answer.setPromptId(getLong(rs,"prompt_id"));
        answer.setAnswer(getString(rs,"answer"));
        answer.setVerified(getBoolean(rs,"verified"));

        return answer;
    }
}
