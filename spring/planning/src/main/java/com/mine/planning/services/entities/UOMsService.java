package com.mine.planning.services.entities;

import com.mine.planning.mappers.UOMRowMapper;
import com.mine.planning.models.entities.UOM;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.namedparam.NamedParameterJdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.*;

@Service
public class UOMsService {

    private static final Logger LOG = LoggerFactory.getLogger(UOMsService.class);

    @Autowired
    private JdbcTemplate db;

    public List<UOM> getAll(){
        String sql = "SELECT * FROM uoms WHERE deleted_at IS NULL ORDER BY id";

        try {
            return db.query(sql, new UOMRowMapper());
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }

    public List<UOM> saveUOMs(List<UOM> uoms) {
        String insertSql = "INSERT INTO uoms (name, abbreviation, description) VALUES (?, ?)";
        String updateSql = "UPDATE uoms SET name = ?, abbreviation = ?, description = ? WHERE id = ?";
        List<UOM> savedUOMs = new ArrayList<>();
        for (UOM uom : uoms) {
            if (uom.getId() == null) {
                db.update(insertSql, uom.getName(), uom.getAbbreviation(), uom.getDescription());
                Long generatedId = db.queryForObject("SELECT LAST_INSERT_ID()", Long.class);
                uom.setId(generatedId);
            } else {
                db.update(updateSql, uom.getName(), uom.getAbbreviation(), uom.getDescription(), uom.getId());
            }
            savedUOMs.add(uom);
        }
        return savedUOMs;
    }

    public void deleteById(long id, boolean hard) {
        String sql;
        if(hard) {
            sql = "DELETE FROM uoms WHERE id = :id";
        } else {
            sql = "UPDATE uoms SET deleted_at = NOW() WHERE id = :id";
        }

        Map<String, Object> params = new HashMap<>();
        params.put("id", id);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        namedParameterJdbcTemplate.update(sql, params);
    }
}
