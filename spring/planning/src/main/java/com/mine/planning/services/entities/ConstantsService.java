package com.mine.planning.services.entities;

import com.mine.planning.mappers.ConstantRowMapper;
import com.mine.planning.models.entities.Constant;
import com.mine.planning.utils.VariableNameUtil;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.namedparam.NamedParameterJdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.*;

@Service
public class ConstantsService {

    private static final Logger LOG = LoggerFactory.getLogger(ConstantsService.class);

    @Autowired
    private JdbcTemplate db;

    public List<Constant> getAll(){
        String sql = "SELECT * FROM constants WHERE deleted_at IS NULL ORDER BY order_number";

        try {
            return db.query(sql, new ConstantRowMapper());
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }

    public List<Constant> saveConstants(List<Constant> constants) {
        constants.forEach(c -> c.setVariableName(VariableNameUtil.removeNonAlphaNumeric(c.getVariableName())));
        String insertSql = "INSERT INTO constants (variable_name, display_name, value, uom_id, order_number) VALUES (?, ?, ?, ?, ?)";
        String updateSql = "UPDATE constants SET variable_name = ?, display_name = ?, value = ?, uom_id = ?, order_number = ? WHERE id = ?";
        List<Constant> savedConstants = new ArrayList<>();
        for (Constant constant : constants) {
            if (constant.getId() == null) {
                db.update(insertSql, constant.getVariableName(), constant.getDisplayName(), constant.getValue(), constant.getUomId(), constant.getOrderNumber());
                Long generatedId = db.queryForObject("SELECT LAST_INSERT_ID()", Long.class);
                constant.setId(generatedId);
            } else {
                db.update(updateSql, constant.getVariableName(), constant.getDisplayName(), constant.getValue(), constant.getUomId(), constant.getOrderNumber(), constant.getId());
            }
            savedConstants.add(constant);
        }
        return savedConstants;
    }

    public void deleteById(long id, boolean hard) {
        String sql;
        if(hard) {
            sql = "DELETE FROM constants WHERE id = :id";
        } else {
            sql = "UPDATE constants SET deleted_at = NOW() WHERE id = :id";
        }

        Map<String, Object> params = new HashMap<>();
        params.put("id", id);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        namedParameterJdbcTemplate.update(sql, params);
    }
}
