package com.rudar.missioncontrol.services.entities;

import com.rudar.missioncontrol.mappers.PromptRowMapper;
import com.rudar.missioncontrol.models.entities.Prompt;
import com.rudar.missioncontrol.repositories.PromptsRepository;
import com.rudar.missioncontrol.services.entities.base.BaseServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.namedparam.NamedParameterJdbcTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.*;

@Service
public class PromptsService extends BaseServiceImpl<Prompt, PromptsRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(PromptsService.class);

    @Autowired
    private JdbcTemplate db;

    public List<Prompt> findAllNotDeletedWithParameterIds(Long promptGroupId) {
        String whereCondition;

        if(promptGroupId == null) whereCondition = "";
        else if(promptGroupId < 1) whereCondition = "AND p.prompt_group_id IS NULL";
        else whereCondition = "AND p.prompt_group_id = ?";

        String sql = String.format("""
                SELECT
                    p.*,
                    GROUP_CONCAT(DISTINCT pa.id ORDER BY pa.id ASC SEPARATOR ',') AS parameter_ids,
                    GROUP_CONCAT(DISTINCT pc.chained_prompt_id ORDER BY pc.chained_prompt_id ASC SEPARATOR ',') AS chained_prompt_ids,
                    NOT (EXISTS (SELECT 1 FROM similarities s WHERE s.prompt_id = p.id)
                    OR EXISTS (SELECT 1 FROM answers a WHERE a.prompt_id = p.id)
                    OR EXISTS (SELECT 1 FROM report_parameters rp WHERE rp.prompt_id = p.id)) AS updatable
                FROM prompts p
                LEFT JOIN parameters pa ON pa.prompt_id = p.id AND pa.is_deleted = 0
                LEFT JOIN prompt_chains pc ON pc.prompt_id = p.id AND pc.is_deleted = 0
                WHERE p.is_deleted = 0 %s
                GROUP BY p.id
                ORDER BY p.order_number
                """, whereCondition);

        try {
            if(!whereCondition.contains("?")) return db.query(sql, new PromptRowMapper());
            else return db.query(sql, new PromptRowMapper(), promptGroupId);
        } catch(DataAccessException e) {
            LOG.error("Failed to find non-deleted parameters", e);
            return Collections.emptyList();
        }
        
    }

    /*
     * This method is important for saving prompt-parameter relationships
     * especially with newly created prompts
     */
    @Override
    public List<Prompt> save(Collection<Prompt> promptsCollection){
        List<Prompt> prompts = (List<Prompt>) promptsCollection;

        // save in map by index
        Map<Integer, List<Long>> promptParameterIdsMap = new HashMap<>();
        Map<Integer, List<Long>> promptChainedPromptIdsMap = new HashMap<>();
        for(int i = 0; i < prompts.size(); i++){
            promptParameterIdsMap.put(i, prompts.get(i).getParameterIds());
            promptChainedPromptIdsMap.put(i, prompts.get(i).getChainedPromptIds());
        }

        // use save and flush
        // this blows away transient fields (parameterIds, chainedPromptIds)
        prompts = super.save(prompts);

        // reset cached parameterIds, chainedPromptIds
        for(int i = 0; i < prompts.size(); i++){
            prompts.get(i).setParameterIds(promptParameterIdsMap.get(i));
            prompts.get(i).setChainedPromptIds(promptChainedPromptIdsMap.get(i));
        }

        // save parameterIds, chainedPromptIds
        this.updatePromptParameters(prompts);
        this.updatePromptChains(prompts);

        return prompts;
    }

    public boolean deletePromptOutputs(Long reportId, List<Long> promptIds){
        if(promptIds == null || promptIds.isEmpty()) return false;

        Map<String, Object> params = new HashMap<>();
        params.put("ids", promptIds);

        String additionalCondition = "";
        if(reportId == null || reportId > 0){
            additionalCondition = "report_id = ? AND";
            params.put("reportId", reportId);
        }

        try {
            NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
            namedParameterJdbcTemplate.update(String.format("UPDATE similarities SET deleted_at = CURRENT_TIMESTAMP WHERE %s prompt_id IN (:ids) AND is_deleted = 0", additionalCondition), params);
            namedParameterJdbcTemplate.update(String.format("UPDATE answers SET deleted_at = CURRENT_TIMESTAMP WHERE %s prompt_id IN (:ids) AND is_deleted = 0 AND verified = 0", additionalCondition), params);
            namedParameterJdbcTemplate.update(String.format("UPDATE report_parameters SET deleted_at = CURRENT_TIMESTAMP WHERE %s prompt_id IN (:ids) AND is_deleted = 0 AND verified = 0", additionalCondition), params);
            return true;
        } catch(DataAccessException e) {
            LOG.error(e.getMessage());
            return false;
        }
    }

    @Transactional
    private void updatePromptChains(Collection<Prompt> prompts) {
        for(Prompt prompt : prompts){
            List<Long> chainedPromptIds = prompt.getChainedPromptIds();
            if (chainedPromptIds != null) {
                chainedPromptIds = chainedPromptIds.stream().filter(Objects::nonNull).distinct().toList();
                prompt.setChainedPromptIds(chainedPromptIds);
            }

            if (chainedPromptIds == null || chainedPromptIds.isEmpty()) {
                db.update("UPDATE prompt_chains SET deleted_at = CURRENT_TIMESTAMP WHERE prompt_id = ? AND is_deleted = 0", prompt.getId());
            } else {
                List<Long> existingChainedPromptIds = db.queryForList("SELECT chained_prompt_id FROM prompt_chains WHERE prompt_id = ? AND is_deleted = 0", Long.class, prompt.getId());

                for (Long existingChainedPromptId : existingChainedPromptIds) {
                    if (!chainedPromptIds.contains(existingChainedPromptId)) {
                        db.update("UPDATE prompt_chains SET deleted_at = CURRENT_TIMESTAMP WHERE prompt_id = ? AND chained_prompt_id = ? AND is_deleted = 0", prompt.getId(), existingChainedPromptId);
                    }
                }

                for (Long chainedPromptId : chainedPromptIds) {
                    if (existingChainedPromptIds.contains(chainedPromptId)) {
                        continue;
                    }

                    int revived = db.update("UPDATE prompt_chains SET deleted_at = NULL WHERE prompt_id = ? AND chained_prompt_id = ? AND is_deleted = 1", prompt.getId(), chainedPromptId);
                    if (revived == 0) {
                        db.update("INSERT INTO prompt_chains (prompt_id, chained_prompt_id) VALUES (?, ?)", prompt.getId(), chainedPromptId);
                    }
                }
            }
        }
    }

    @Transactional
    private void updatePromptParameters(Collection<Prompt> prompts) {
        for(Prompt prompt : prompts){
            if (prompt.getParameterIds() == null || prompt.getParameterIds().isEmpty()) {
                // Set prompt_id to null for all parameters currently associated with this promptId
                db.update("UPDATE parameters SET prompt_id = NULL WHERE prompt_id = ?", prompt.getId());
            } else {
                // Fetch current parameter_ids associated with this promptId
                List<Long> existingParameterIds = db.queryForList("SELECT id FROM parameters WHERE prompt_id = ?", Long.class, prompt.getId());

                // Dissociate parameter_ids that are no longer in the list by setting their prompt_id to NULL
                for (Long existingParameterId : existingParameterIds) {
                    if (!prompt.getParameterIds().contains(existingParameterId)) {
                        db.update("UPDATE parameters SET prompt_id = NULL WHERE id = ?", existingParameterId);
                    }
                }

                // Associate new parameter_ids with this promptId by updating their prompt_id
                for (Long parameterId : prompt.getParameterIds()) {
                    if (!existingParameterIds.contains(parameterId)) {
                        db.update("UPDATE parameters SET prompt_id = ? WHERE id = ?", prompt.getId(), parameterId);
                    }
                }
            }
        }
    }
}
