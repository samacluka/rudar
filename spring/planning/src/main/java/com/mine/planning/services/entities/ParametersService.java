package com.mine.planning.services.entities;

import com.mine.planning.mappers.ParameterRowMapper;
import com.mine.planning.models.entities.Parameter;
import com.mine.planning.repositories.ParametersRepository;
import com.mine.planning.services.entities.base.BaseServiceImpl;
import com.mine.planning.utils.StringUtil;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class ParametersService extends BaseServiceImpl<Parameter, ParametersRepository> {

    @Autowired
    private JdbcTemplate db;

    private static final Logger LOG = LoggerFactory.getLogger(ParametersService.class);

    @Override
    public List<Parameter> findAllWhereNotDeleted(){
        String sql = """
                SELECT
                    p.*,
                    COUNT(rp.id)=0 AS updatable
                FROM parameters p
                LEFT JOIN report_parameters rp ON rp.parameter_id = p.id AND rp.deleted_at IS NULL
                WHERE p.deleted_at IS NULL
                GROUP BY p.id
                """;
        return db.query(sql, new ParameterRowMapper());
    }

    public List<Parameter> save(List<Parameter> parameters) {
        if(parameters == null || parameters.isEmpty()) return parameters;
        parameters.forEach(p -> p.setVariableName(StringUtil.removeAndCamelCase(p.getVariableName())));
        return super.save(parameters);
    }

}
