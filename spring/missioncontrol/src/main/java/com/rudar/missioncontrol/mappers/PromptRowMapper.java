package com.rudar.missioncontrol.mappers;

import com.rudar.missioncontrol.models.entities.Prompt;
import org.springframework.jdbc.core.RowMapper;
import org.springframework.lang.NonNull;

import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.Arrays;
import java.util.List;
import java.util.Objects;

import static com.rudar.missioncontrol.utils.RowMapperUtil.*;

public class PromptRowMapper implements RowMapper<Prompt> {
    @Override
    public Prompt mapRow(@NonNull ResultSet rs, int rowNum) throws SQLException {
        Prompt prompt = new Prompt();
        prompt.setId(getLong(rs,"id"));
        prompt.setName(getString(rs,"name"));
        prompt.setPromptGroupId(getLong(rs,"prompt_group_id"));
        prompt.setText(getString(rs, "text"));
        prompt.setOrderNumber(getInt(rs, "order_number"));
        prompt.setUpdatable(getBoolean(rs, "updatable"));

        String parameterIdString = getString(rs, "parameter_ids");
        if(parameterIdString != null) {
            String[] parameterIdStrings = parameterIdString.split(",");
            List<Long> parameterIds = Arrays.stream(parameterIdStrings).filter(Objects::nonNull).map(Long::parseLong).toList();
            prompt.setParameterIds(parameterIds);
        }

        String chainedPromptIdString = getString(rs, "chained_prompt_ids");
        if(chainedPromptIdString != null) {
            String[] chainedPromptIdStrings = chainedPromptIdString.split(",");
            List<Long> chainedPromptIds = Arrays.stream(chainedPromptIdStrings).filter(Objects::nonNull).map(Long::parseLong).toList();
            prompt.setChainedPromptIds(chainedPromptIds);
        }

        return prompt;
    }
}
