package com.rudar.missioncontrol.services.entities;

import com.rudar.missioncontrol.mappers.ParameterRowMapper;
import com.rudar.missioncontrol.models.entities.Parameter;
import com.rudar.missioncontrol.repositories.ParametersRepository;
import com.rudar.missioncontrol.services.entities.base.BaseServiceImpl;
import com.rudar.missioncontrol.utils.StringUtil;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.Collections;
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
                WHERE pa.is_deleted = 0 %s
                GROUP BY pa.id
                """, whereCondition);

        try {
            if(!whereCondition.contains("?")) return db.query(sql, new ParameterRowMapper());
            else return db.query(sql, new ParameterRowMapper(), promptGroupId);
        } catch(DataAccessException e){
            LOG.error("Failed to find non-deleted parameters", e);
            return Collections.emptyList();
        }
    }

    public List<Parameter> save(List<Parameter> parameters) {
        if(parameters == null || parameters.isEmpty()) return parameters;
        parameters.forEach(p -> p.setVariableName(StringUtil.alphanumericAndCamelCase(p.getVariableName())));
        return super.save(parameters);
    }

}
