package com.mine.planning.services.entities;

import com.mine.planning.mappers.DimensionRowMapper;
import com.mine.planning.models.entities.Dimension;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.namedparam.NamedParameterJdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.*;

@Service
public class DimensionsService {

    private static final Logger LOG = LoggerFactory.getLogger(DimensionsService.class);

    @Autowired
    private JdbcTemplate db;

    public List<Dimension> getAll(){
        String sql = "SELECT * FROM dimensions WHERE deleted_at IS NULL ORDER BY id";

        try {
            return db.query(sql, new DimensionRowMapper());
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }

    public List<Dimension> save(List<Dimension> dimensions) {
        if(dimensions == null || dimensions.isEmpty()) return dimensions;
        String insertSql = "INSERT INTO dimensions (name, pint_name) VALUES (?, ?)";
        String updateSql = "UPDATE dimensions SET name = ?, pint_name = ? WHERE id = ?";
        List<Dimension> savedDimensions = new ArrayList<>();
        for (Dimension dimension : dimensions) {
            if (dimension.getId() == null || dimension.getId() <= 0) {
                db.update(insertSql, dimension.getName(), dimension.getPintName());
                Long generatedId = db.queryForObject("SELECT LAST_INSERT_ID()", Long.class);
                dimension.setId(generatedId);
            } else {
                db.update(updateSql, dimension.getName(), dimension.getPintName(), dimension.getId());
            }
            savedDimensions.add(dimension);
        }
        return savedDimensions;
    }

    public void deleteById(Long id, boolean hard){
        deleteByIds(Collections.singletonList(id), hard);
    }

    public void deleteByIds(List<Long> ids, boolean hard) {
        if(ids == null) return;
        ids = ids.stream().filter(Objects::nonNull).toList();
        if(ids.isEmpty()) return;

        String sql;
        if(hard) {
            sql = "DELETE FROM dimensions WHERE id IN (:ids)";
        } else {
            sql = "UPDATE dimensions SET deleted_at = NOW() WHERE id IN (:ids)";
        }

        Map<String, Object> params = new HashMap<>();
        params.put("ids", ids);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        namedParameterJdbcTemplate.update(sql, params);
    }
}
