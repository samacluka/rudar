package com.mine.planning.services.entities;

import com.mine.planning.mappers.PromptRowMapper;
import com.mine.planning.models.entities.Prompt;
import com.mine.planning.services.communication.FlaskService;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.ResultSetExtractor;
import org.springframework.jdbc.core.namedparam.MapSqlParameterSource;
import org.springframework.jdbc.core.namedparam.NamedParameterJdbcTemplate;
import org.springframework.stereotype.Service;

import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.*;
import java.util.function.Function;
import java.util.stream.Collectors;

@Service
public class PromptsService {

    private static final Logger LOG = LoggerFactory.getLogger(PromptsService.class);

    @Autowired
    private JdbcTemplate db;

    @Autowired
    private FlaskService flaskService;

    public List<Prompt> getAll() {
        String sql = "SELECT * FROM prompts WHERE deleted_at IS NULL ORDER BY order_number";

        try {
            List<Prompt> prompts = db.query(sql, new PromptRowMapper());
            if(prompts == null || prompts.isEmpty()) return Collections.emptyList();
            Map<Long, List<Long>> parameterIds = getParameterIds(prompts.stream().map(Prompt::getId).toList());
            for(Prompt prompt : prompts){
                prompt.setParameterIds(parameterIds.get(prompt.getId()));
            }
            return prompts;
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }

    private Map<Long, List<Long>> getParameterIds(List<Long> ids) {
        String sql = "SELECT prompt_id, parameter_id FROM prompt_parameters WHERE prompt_id IN (:prompt_ids)";

        MapSqlParameterSource parameters = new MapSqlParameterSource();
        parameters.addValue("prompt_ids", ids);

        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        return namedParameterJdbcTemplate.query(sql, parameters, new ResultSetExtractor<Map<Long, List<Long>>>() {
            @Override
            public Map<Long, List<Long>> extractData(ResultSet rs) throws SQLException {
                Map<Long, List<Long>> result = new HashMap<>();
                while (rs.next()) {
                    Long promptId = rs.getLong("prompt_id");
                    Long parameterId = rs.getLong("parameter_id");

                    result.computeIfAbsent(promptId, k -> new ArrayList<>()).add(parameterId);
                }
                return result;
            }
        });
    }

    public List<Prompt> save(List<Prompt> prompts) {
        if(prompts == null || prompts.isEmpty()) return prompts;
        String insertSql = "INSERT INTO prompts (search_prompt, search_embedding, llm_prompt, llm_output_format, order_number) VALUES (?, ?, ?, ?)";
        String updateSql = "UPDATE prompts SET search_prompt = ?, search_embedding = ?, llm_prompt = ?, llm_output_format = ?, order_number = ? WHERE id = ?";
        List<Prompt> savedPrompts = new ArrayList<>();
        for (Prompt prompt : prompts) {
            if (prompt.getId() == null) {
                db.update(insertSql, prompt.getSearchPrompt(), prompt.getSearchEmbedding(), prompt.getLlmPrompt(), prompt.getLlmOutputFormat(), prompt.getOrderNum());
                Long generatedId = db.queryForObject("SELECT LAST_INSERT_ID()", Long.class);
                prompt.setId(generatedId);
            } else {
                db.update(updateSql, prompt.getSearchPrompt(), prompt.getSearchEmbedding(), prompt.getLlmPrompt(), prompt.getLlmOutputFormat(), prompt.getOrderNum(), prompt.getId());
            }

            updatePromptParameters(prompt.getId(), prompt.getParameterIds());

            savedPrompts.add(prompt);
        }
        return savedPrompts;
    }

    private void updatePromptParameters(Long promptId, List<Long> parameterIds) {
        if (parameterIds == null || parameterIds.isEmpty()) {
            db.update("DELETE FROM prompt_parameters WHERE prompt_id = ?", promptId);
        } else {
            // Fetch current parameter_ids for this promptId
            List<Long> existingParameterIds = db.queryForList("SELECT parameter_id FROM prompt_parameters WHERE prompt_id = ?", Long.class, promptId);

            // Delete parameter_ids that are no longer associated
            for (Long existingParameterId : existingParameterIds) {
                if (!parameterIds.contains(existingParameterId)) {
                    db.update("DELETE FROM prompt_parameters WHERE prompt_id = ? AND parameter_id = ?", promptId, existingParameterId);
                }
            }

            // Insert new parameter_ids that aren't already associated
            for (Long parameterId : parameterIds) {
                if (!existingParameterIds.contains(parameterId)) {
                    db.update("INSERT INTO prompt_parameters (prompt_id, parameter_id) VALUES (?, ?)", promptId, parameterId);
                }
            }
        }
    }

    public void deleteById(Long id, boolean hard){
        deleteByIds(Collections.singletonList(id), hard);
    }

    public void deleteByIds(List<Long> ids, boolean hard) {
        if(ids == null) return;
        ids = ids.stream().filter(Objects::nonNull).toList();
        if(ids.isEmpty()) return;

        String parameterSQL = null;

        String sql;
        if(hard) {
            sql = "DELETE FROM prompts WHERE id IN (:ids)";
        } else {
            parameterSQL = "DELETE FROM prompt_parameters WHERE prompt_id IN (:ids)";
            sql = "UPDATE prompts SET deleted_at = NOW() WHERE id IN (:ids)";
        }

        Map<String, Object> params = new HashMap<>();
        params.put("ids", ids);

        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        if(parameterSQL != null) namedParameterJdbcTemplate.update(parameterSQL, params);
        namedParameterJdbcTemplate.update(sql, params);
    }

    private List<Long> calculatePromptIdsThatNeedEmbeddingUpdate(List<Prompt> newPrompts, List<Prompt> _oldPrompts){
        Map<Long, Prompt> oldPrompts = _oldPrompts.stream().collect(Collectors.toMap(Prompt::getId, Function.identity()));
        List<Long> idsForNewEmbedding = new ArrayList<>();
        for(Prompt newPrompt : newPrompts){
            Prompt oldPrompt = oldPrompts.get(newPrompt.getId());
            if(oldPrompt == null || !Objects.equals(oldPrompt.getSearchPrompt(), newPrompt.getSearchPrompt())){
                idsForNewEmbedding.add(newPrompt.getId());
            }
        }
        return idsForNewEmbedding;
    }

    public Boolean generatePromptEmbeddings(List<Prompt> newPrompts, List<Prompt> oldPrompts){
        List<Long> idsForNewEmbedding = calculatePromptIdsThatNeedEmbeddingUpdate(newPrompts, oldPrompts);
        if(idsForNewEmbedding.isEmpty()) return Boolean.TRUE;
        return flaskService.generatePromptEmbeddings(idsForNewEmbedding);
    }
}


