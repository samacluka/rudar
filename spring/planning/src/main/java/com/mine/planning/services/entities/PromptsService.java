package com.mine.planning.services.entities;

import com.mine.planning.mappers.PromptRowMapper;
import com.mine.planning.models.entities.Prompt;
import com.mine.planning.services.communication.FlaskService;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.namedparam.NamedParameterJdbcTemplate;
import org.springframework.stereotype.Service;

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
            return db.query(sql, new PromptRowMapper());
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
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
            savedPrompts.add(prompt);
        }
        return savedPrompts;
    }

    public void deleteById(Long id, boolean hard){
        deleteByIds(Collections.singletonList(id), hard);
    }

    public void deleteByIds(List<Long> ids, boolean hard) {
        if(ids == null) return;
        ids = ids.stream().filter(Objects::nonNull).toList();
        if(ids.isEmpty()) return;

        String sql;
        if(hard) {
            sql = "DELETE FROM prompts WHERE id IN (:ids)";
        } else {
            sql = "UPDATE prompts SET deleted_at = NOW() WHERE id IN (:ids)";
        }

        Map<String, Object> params = new HashMap<>();
        params.put("ids", ids);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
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


