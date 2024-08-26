package com.mine.planning.services.entities;

import com.mine.planning.mappers.ParameterRowMapper;
import com.mine.planning.models.entities.Parameter;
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
public class ParametersService {

    private static final Logger LOG = LoggerFactory.getLogger(ParametersService.class);

    @Autowired
    private JdbcTemplate db;

    public List<Parameter> getAll(){
        String sql = "SELECT * FROM parameters WHERE deleted_at IS NULL ORDER BY id";

        try {
            return db.query(sql, new ParameterRowMapper());
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }

    public List<Parameter> save(List<Parameter> parameters) {
        if(parameters == null || parameters.isEmpty()) return parameters;
        parameters.forEach(p -> p.setVariableName(StringUtil.removeAndCamelCase(p.getVariableName())));
        String insertSql = "INSERT INTO parameters (variable_name, display_name, short_description, data_type_id, uom_id, order_number) VALUES (?, ?, ?, ?, ?, ?)";
        String updateSql = "UPDATE parameters SET variable_name = ?, display_name = ?, short_description = ?, data_type_id = ?, uom_id = ?, order_number = ? WHERE id = ?";
        List<Parameter> savedParameters = new ArrayList<>();
        for (Parameter parameter : parameters) {
            if (parameter.getId() == null || parameter.getId() <= 0) {
                db.update(insertSql, parameter.getVariableName(), parameter.getDisplayName(), parameter.getShortDescription(), parameter.getDataTypeId(), parameter.getOrderNumber(), parameter.getUomId());
                Long generatedId = db.queryForObject("SELECT LAST_INSERT_ID()", Long.class);
                parameter.setId(generatedId);
            } else {
                db.update(updateSql, parameter.getVariableName(), parameter.getDisplayName(), parameter.getShortDescription(), parameter.getDataTypeId(), parameter.getUomId(), parameter.getOrderNumber(), parameter.getId());
            }
            savedParameters.add(parameter);
        }
        return savedParameters;
    }

    public void deleteById(Long id, boolean hard){
        deleteByIds(Collections.singletonList(id), hard);
    }

    public void deleteByIds(List<Long> ids, boolean hard) {
        if(ids == null) return;
        ids = ids.stream().filter(Objects::nonNull).toList();
        if(ids.isEmpty()) return;

        String sql;
        String reportParametersSQL;
        if(hard) {
            sql = "DELETE FROM parameters WHERE id IN (:ids)";
            reportParametersSQL = "DELETE FROM report_parameters WHERE parameter_id IN (:ids)";
        } else {
            sql = "UPDATE parameters SET deleted_at = NOW() WHERE id IN (:ids)";
            reportParametersSQL = "UPDATE report_parameters SET deleted_at = NOW() WHERE parameter_id IN (:ids)";
        }

        Map<String, Object> params = new HashMap<>();
        params.put("ids", ids);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        namedParameterJdbcTemplate.update(sql, params);
        namedParameterJdbcTemplate.update(reportParametersSQL, params);
    }
}
