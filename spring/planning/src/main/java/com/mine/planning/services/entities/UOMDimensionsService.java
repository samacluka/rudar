package com.mine.planning.services.entities;

import com.mine.planning.mappers.UOMDimensionRowMapper;
import com.mine.planning.models.entities.UOMDimension;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.namedparam.NamedParameterJdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.*;

@Service
public class UOMDimensionsService {

    private static final Logger LOG = LoggerFactory.getLogger(UOMDimensionsService.class);

    @Autowired
    private JdbcTemplate db;

    public List<UOMDimension> getAll(){
        String sql = "SELECT * FROM uom_dimensions WHERE deleted_at IS NULL ORDER BY id";

        try {
            return db.query(sql, new UOMDimensionRowMapper());
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }

    public List<UOMDimension> save(List<UOMDimension> uomDimensions) {
        if(uomDimensions == null || uomDimensions.isEmpty()) return uomDimensions;
        String insertSql = "INSERT INTO uom_dimensions (name, pint_name) VALUES (?, ?)";
        String updateSql = "UPDATE uom_dimensions SET name = ?, pint_name = ? WHERE id = ?";
        List<UOMDimension> savedUOMDimensions = new ArrayList<>();
        for (UOMDimension uomDimension : uomDimensions) {
            if (uomDimension.getId() == null || uomDimension.getId() <= 0) {
                db.update(insertSql, uomDimension.getName(), uomDimension.getPintName());
                Long generatedId = db.queryForObject("SELECT LAST_INSERT_ID()", Long.class);
                uomDimension.setId(generatedId);
            } else {
                db.update(updateSql, uomDimension.getName(), uomDimension.getPintName(), uomDimension.getId());
            }
            savedUOMDimensions.add(uomDimension);
        }
        return savedUOMDimensions;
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
            sql = "DELETE FROM uom_dimensions WHERE id IN (:ids)";
        } else {
            sql = "UPDATE uom_dimensions SET deleted_at = NOW() WHERE id IN (:ids)";
        }

        Map<String, Object> params = new HashMap<>();
        params.put("ids", ids);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        namedParameterJdbcTemplate.update(sql, params);
    }
}
