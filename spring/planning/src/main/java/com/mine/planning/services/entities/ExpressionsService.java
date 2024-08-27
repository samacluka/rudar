package com.mine.planning.services.entities;

import com.mine.planning.models.entities.Expression;
import com.mine.planning.repositories.ExpressionsRepository;
import com.mine.planning.services.entities.base.BaseServiceImpl;
import com.mine.planning.utils.StringUtil;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

import java.util.*;

@Service
public class ExpressionsService extends BaseServiceImpl<Expression, ExpressionsRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(ExpressionsService.class);

    public List<Expression> getAll(){
        return this.repository.findAllByDeletedAtIsNullOrderByOrderNumberAsc();
    }

    @Override
    public List<Expression> saveAll(List<Expression> expressions) {
        if(expressions == null || expressions.isEmpty()) return expressions;
        expressions.forEach(e -> e.setVariableName(StringUtil.removeAndCamelCase(e.getVariableName())));
        return this.repository.saveAllAndFlush(expressions);
    }

    public void deleteByIdsIn(Long id, boolean hard){
        deleteByIdsIn(Collections.singletonList(id), hard);
    }

    public void deleteByIdsIn(List<Long> ids, boolean hard) {
        this.deleteById(ids, hard);
    }
}
