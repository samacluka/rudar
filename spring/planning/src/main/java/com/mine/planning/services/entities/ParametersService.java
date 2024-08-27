package com.mine.planning.services.entities;

import com.mine.planning.mappers.ParameterRowMapper;
import com.mine.planning.models.entities.Parameter;
import com.mine.planning.repositories.ParametersRepository;
import com.mine.planning.services.entities.base.BaseServiceImpl;
import com.mine.planning.utils.StringUtil;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.namedparam.NamedParameterJdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.*;

@Service
public class ParametersService extends BaseServiceImpl<Parameter, ParametersRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(ParametersService.class);

    @Autowired
    private ReportParametersService reportParametersService;

    public List<Parameter> save(List<Parameter> parameters) {
        if(parameters == null || parameters.isEmpty()) return parameters;
        parameters.forEach(p -> p.setVariableName(StringUtil.removeAndCamelCase(p.getVariableName())));
        return this.saveAll(parameters);
    }

    public void deleteByIdsIn(Long id, boolean hard){
        deleteByIdsIn(Collections.singletonList(id), hard);
    }

    public void deleteByIdsIn(List<Long> ids, boolean hard) {
        reportParametersService.deleteByParameterIds(ids, hard);
        this.deleteById(ids, hard);
    }
}
