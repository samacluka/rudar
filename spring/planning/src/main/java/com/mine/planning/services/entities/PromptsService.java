package com.mine.planning.services.entities;

import com.mine.planning.models.entities.Prompt;
import com.mine.planning.repositories.PromptsRepository;
import com.mine.planning.services.communication.FlaskService;
import com.mine.planning.services.entities.base.BaseServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.*;
import java.util.function.Function;
import java.util.stream.Collectors;

@Service
public class PromptsService extends BaseServiceImpl<Prompt, PromptsRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(PromptsService.class);

    @Autowired
    private FlaskService flaskService;

    @Autowired
    private ParametersService parametersService;

    public List<Prompt> findAllOrderedAndNotDeleted() {
        return this.repository.findAllByDeletedAtIsNullOrderByOrderNumberAsc();
    }

    public void deleteByIdsIn(Long id, boolean hard){
        deleteByIdsIn(Collections.singletonList(id), hard);
    }

    public void deleteByIdsIn(List<Long> ids, boolean hard) {
        if(hard) {
            parametersService.deleteByIdsIn(ids, true);
        }
        this.deleteById(ids, hard);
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
        return flaskService.generatePromptEmbeddings(idsForNewEmbedding);
    }
}


