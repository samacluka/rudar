package com.mine.planning.services.entities;

import com.mine.planning.models.entities.Constant;
import com.mine.planning.repositories.ConstantsRepository;
import com.mine.planning.services.entities.base.BaseServiceImpl;
import com.mine.planning.utils.StringUtil;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class ConstantsService extends BaseServiceImpl<Constant, ConstantsRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(ConstantsService.class);

    public List<Constant> save(List<Constant> constants) {
        if(constants == null || constants.isEmpty()) return constants;
        constants.forEach(e -> e.setVariableName(StringUtil.removeAndCamelCase(e.getVariableName())));
        return super.save(constants);
    }

}
