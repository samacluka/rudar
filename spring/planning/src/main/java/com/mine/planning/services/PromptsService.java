package com.mine.planning.services;

import com.mine.planning.mappers.PromptRowMapper;
import com.mine.planning.models.Prompt;
import com.mine.planning.models.requests.GeneratePromptEmbeddingsRequest;
import com.mine.planning.models.responses.SuccessResponse;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.namedparam.NamedParameterJdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.*;
import java.util.function.Function;
import java.util.stream.Collectors;

@Service
public class PromptsService {

    @Autowired
    private JdbcTemplate db;

    @Autowired
    private HttpClientService httpClientService;

    @Value("${flask.host}")
    private String flaskHost;

    @Value("${flask.port}")
    private String flaskPort;

    public List<Prompt> getAllPrompts() {
        String sql = "SELECT id, search_prompt, llm_prompt, llm_output_format, order_number FROM prompts WHERE deleted_at IS NULL ORDER BY order_number";
        return db.query(sql, new PromptRowMapper());
    }

    public List<Prompt> savePrompts(List<Prompt> prompts) {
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

    public void deletePrompts(Collection<Long> promptIds) {
        String sql = "DELETE FROM prompts WHERE id IN (:ids)";
        Map<String, Object> params = new HashMap<>();
        params.put("ids", promptIds);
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

        GeneratePromptEmbeddingsRequest generatePromptEmbeddingsRequest = new GeneratePromptEmbeddingsRequest(idsForNewEmbedding);
        String url = String.format("http://%s:%s%s", flaskHost, flaskPort, "/api/generatePromptEmbeddings");
        return httpClientService.post(url, generatePromptEmbeddingsRequest, SuccessResponse.class).body().getSuccess();
    }
}


