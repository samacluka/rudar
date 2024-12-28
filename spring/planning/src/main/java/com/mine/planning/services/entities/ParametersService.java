package com.mine.planning.services.entities;

import com.mine.planning.mappers.ParameterRowMapper;
import com.mine.planning.mappers.PromptRowMapper;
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
        return this.findAllWhereNotDeleted(null);
    }

    public List<Parameter> findAllWhereNotDeleted(Long promptGroupId){
        String whereCondition;

        if(promptGroupId == null) whereCondition = "";
        else if(promptGroupId < 1) whereCondition = "AND pr.prompt_group_id IS NULL";
        else whereCondition = "AND pr.prompt_group_id = ?";

        String sql = String.format("""
                SELECT
                    pa.*,
                    NOT EXISTS (SELECT 1 FROM report_parameters rp WHERE rp.parameter_id = pa.id) AS updatable
                FROM parameters pa
                LEFT JOIN prompts pr ON pr.id = pa.prompt_id
                WHERE pa.deleted_at IS NULL %s
                GROUP BY pa.id
                """, whereCondition);

        if(!whereCondition.contains("?")) return db.query(sql, new ParameterRowMapper());
        else return db.query(sql, new ParameterRowMapper(), promptGroupId);
    }

    public List<Parameter> save(List<Parameter> parameters) {
        if(parameters == null || parameters.isEmpty()) return parameters;
        parameters.forEach(p -> p.setVariableName(StringUtil.removeAndCamelCase(p.getVariableName())));
        return super.save(parameters);
    }

}
