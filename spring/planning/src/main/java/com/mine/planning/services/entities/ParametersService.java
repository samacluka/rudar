package com.mine.planning.services.entities;

import com.mine.planning.models.entities.Parameter;
import com.mine.planning.repositories.ParametersRepository;
import com.mine.planning.services.entities.base.BaseServiceImpl;
import com.mine.planning.utils.StringUtil;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

import java.util.*;

@Service
public class ParametersService extends BaseServiceImpl<Parameter, ParametersRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(ParametersService.class);

    public List<Parameter> save(List<Parameter> parameters) {
        if(parameters == null || parameters.isEmpty()) return parameters;
        parameters.forEach(p -> p.setVariableName(StringUtil.removeAndCamelCase(p.getVariableName())));
        return super.save(parameters);
    }

}
