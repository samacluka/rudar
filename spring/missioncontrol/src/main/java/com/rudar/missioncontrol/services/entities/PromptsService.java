package com.rudar.missioncontrol.services.entities;

import com.rudar.missioncontrol.mappers.PromptRowMapper;
import com.rudar.missioncontrol.models.entities.Prompt;
import com.rudar.missioncontrol.repositories.PromptsRepository;
import com.rudar.missioncontrol.services.communication.RabbitMQSender;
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

    @Autowired
    private RabbitMQSender rabbitMQSender;

    @Autowired
    private ReportsService reportsService;

    @Autowired
    private ParametersService parametersService;

    public List<Prompt> findAllNotDeletedWithParameterIds(Long promptGroupId) {
        String whereCondition;

        if(promptGroupId == null) whereCondition = "";
        else if(promptGroupId < 1) whereCondition = "AND p.prompt_group_id IS NULL";
        else whereCondition = "AND p.prompt_group_id = ?";

        String sql = String.format("""
                SELECT
                    p.*,
                    GROUP_CONCAT(DISTINCT pa.id ORDER BY pa.id ASC SEPARATOR ',') AS parameter_ids,
                    NOT (EXISTS (SELECT 1 FROM similarities s WHERE s.prompt_id = p.id)
                    OR EXISTS (SELECT 1 FROM answers a WHERE a.prompt_id = p.id)
                    OR EXISTS (SELECT 1 FROM report_parameters rp WHERE rp.prompt_id = p.id)) AS updatable
                FROM prompts p
                LEFT JOIN parameters pa ON pa.prompt_id = p.id AND pa.is_deleted = 0
                WHERE p.is_deleted = 0 %s
                GROUP BY p.id
                ORDER BY p.order_number
                """, whereCondition);

        if(!whereCondition.contains("?")) return db.query(sql, new PromptRowMapper());
        else return db.query(sql, new PromptRowMapper(), promptGroupId);
    }

    /*
     * This method is important for saving prompt-parameter relationships
     * especially with newly created prompts
     */
    @Override
    public List<Prompt> save(List<Prompt> prompts){
        // banking on consistent indexes
        // save parameters in map by index
        Map<Integer, List<Long>> promptParameterIdsMap = new HashMap<>();
        for(int i = 0; i < prompts.size(); i++){
            promptParameterIdsMap.put(i, prompts.get(i).getParameterIds());
        }

        // use save and flush
        // this blows away transient fields (parameterIds)
        prompts = super.save(prompts);

        // reset cached parameterIds
        for(int i = 0; i < prompts.size(); i++){
            prompts.get(i).setParameterIds(promptParameterIdsMap.get(i));
        }

        // save parameterIds
        this.updatePromptParameters(prompts);

        // if the search prompt was modified NULLIFY the search embedding (will be regenerated in python)
        nullIfyNecessarySearchEmbeddings(prompts);

        return prompts;
    }

    public boolean deletePromptOutputsByReport(long reportId, long promptId){
        try {
            db.update("UPDATE similarities SET deleted_at = CURRENT_TIMESTAMP WHERE report_id = ? AND prompt_id = ? AND is_deleted = 0", reportId, promptId);
            db.update("UPDATE answers SET deleted_at = CURRENT_TIMESTAMP WHERE report_id = ? AND prompt_id = ? AND is_deleted = 0 AND verified = 0", reportId, promptId);
            db.update("UPDATE report_parameters SET deleted_at = CURRENT_TIMESTAMP WHERE report_id = ? AND prompt_id = ? AND is_deleted = 0 AND verified = 0", reportId, promptId);
            return true;
        } catch(DataAccessException e) {
            LOG.error(e.getMessage());
            return false;
        }
    }

    public boolean deletePromptOutputs(List<Long> promptIds){
        if(promptIds == null || promptIds.isEmpty()) return false;
        Map<String, Object> params = new HashMap<>();
        params.put("ids", promptIds);
        try {
            NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
            namedParameterJdbcTemplate.update("UPDATE similarities SET deleted_at = CURRENT_TIMESTAMP WHERE prompt_id IN (:ids) AND is_deleted = 0", params);
            namedParameterJdbcTemplate.update("UPDATE answers SET deleted_at = CURRENT_TIMESTAMP WHERE prompt_id IN (:ids) AND is_deleted = 0 AND verified = 0", params);
            namedParameterJdbcTemplate.update("UPDATE report_parameters SET deleted_at = CURRENT_TIMESTAMP WHERE prompt_id IN (:ids) AND is_deleted = 0 AND verified = 0", params);
            return true;
        } catch(DataAccessException e) {
            LOG.error(e.getMessage());
            return false;
        }
    }

    @Transactional
    private void updatePromptParameters(List<Prompt> prompts) {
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

    private void nullIfyNecessarySearchEmbeddings(List<Prompt> prompts){
        Map<String, Object> params = new HashMap<>();
        List<Long> ids = prompts.stream().map(Prompt::getId).toList();
        if(ids.isEmpty()) return;
        params.put("ids", ids);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        namedParameterJdbcTemplate.update("UPDATE prompts SET search_embedding = NULL WHERE id IN (:ids)", params);
    }
}


