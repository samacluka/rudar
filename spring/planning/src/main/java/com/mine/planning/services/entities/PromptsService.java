package com.mine.planning.services.entities;

import com.mine.planning.models.entities.Parameter;
import com.mine.planning.models.entities.Prompt;
import com.mine.planning.models.filters.ListQuery;
import com.mine.planning.repositories.PromptsRepository;
import com.mine.planning.services.communication.RabbitMQSender;
import com.mine.planning.services.entities.base.BaseServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.*;
import java.util.function.Function;
import java.util.stream.Collectors;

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

    public List<Prompt> findAllOrderedAndNotDeleted() {
        List<Prompt> prompts = this.repository.findAllByDeletedAtIsNullOrderByOrderNumberAsc();
        Map<Long, Prompt> promptsMap = prompts.stream().collect(Collectors.toMap(Prompt::getId, Function.identity()));
        List<Parameter> parameters = parametersService.findAllWhereNotDeleted();
        for(Parameter parameter : parameters){
            if(parameter.getPromptId() == null || !promptsMap.containsKey(parameter.getPromptId())) {
                continue;
            }
            else if(promptsMap.get(parameter.getPromptId()).getParameterIds() == null) {
                promptsMap.get(parameter.getPromptId()).setParameterIds(new ArrayList<>());
            }
            promptsMap.get(parameter.getPromptId()).getParameterIds().add(parameter.getId());
        }
        return new ArrayList<>(promptsMap.values());
    }

    /**
     *
     * This method is important for saving prompt-parameter relationships
     * especially with newly created prompts
     *
     * @param prompts
     * @return
     */
    @Override
    public List<Prompt> save(List<Prompt> prompts){

        // banking on consistent indexes
        // save parameters in map by index
        Map<Integer, List<Long>> promptParameterIdsMap = new HashMap<>();
        for(int i = 0; i < prompts.size(); i++){
            if(prompts.get(i) == null) continue;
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

        return prompts;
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

    public boolean run(List<Long> promptIds, List<Long> reportIds){
        if(promptIds == null || promptIds.isEmpty() || reportIds == null || reportIds.isEmpty()) return false;
        Set<Long> pids = new HashSet<>(promptIds);
        Set<Long> rids = new HashSet<>(reportIds);
        for(Long rid : rids){
            for(Long pid : pids){
                rabbitMQSender.queueRunPrompt(pid, rid);
            }
        }
        return true;
    }

    public void runAll(List<Long> promptIds, ListQuery listQuery){
        int limit = 50;
        int offset = 0;

        List<Long> reportIds;
        boolean success;
        do {
            listQuery.setLimit(limit);
            listQuery.setOffset(offset);

            reportIds = reportsService.getReportIds(listQuery);
            success = run(promptIds, reportIds);

            offset += limit;
        } while(!reportIds.isEmpty() && success);
    }

    @Override
    public void deleteById(Long id, boolean hard){
        deleteById(Collections.singletonList(id), hard);
    }

    @Override
    public void deleteById(List<Long> ids, boolean hard) {
        if(hard) {
            parametersService.deleteById(ids, true);
        }
        super.deleteById(ids, hard);
    }

    private List<Long> calculatePromptIdsThatNeedEmbeddingUpdate(List<Prompt> newPrompts, List<Prompt> _oldPrompts){
        Map<Long, Prompt> oldPrompts = _oldPrompts.stream().collect(Collectors.toMap(Prompt::getId, Function.identity()));
        List<Long> idsForNewEmbedding = new ArrayList<>();
        for(Prompt newPrompt : newPrompts){
            Prompt oldPrompt = oldPrompts.get(newPrompt.getId());
            if(oldPrompt == null || !Objects.equals(oldPrompt.getSearchPrompt(), newPrompt.getSearchPrompt())){
                if(newPrompt.getSearchPrompt() != null && !newPrompt.getSearchPrompt().isBlank()) {
                    idsForNewEmbedding.add(newPrompt.getId());
                }
            }
        }
        return idsForNewEmbedding;
    }

    public void generatePromptEmbeddings(List<Prompt> newPrompts, List<Prompt> oldPrompts){
        List<Long> idsForNewEmbedding = calculatePromptIdsThatNeedEmbeddingUpdate(newPrompts, oldPrompts);
        rabbitMQSender.generatePromptEmbeddings(idsForNewEmbedding);
    }
}


