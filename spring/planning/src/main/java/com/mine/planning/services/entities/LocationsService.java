package com.mine.planning.services.entities;

import com.mine.planning.mappers.LocationRowMapper;
import com.mine.planning.models.entities.Location;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.namedparam.NamedParameterJdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.*;

@Service
public class LocationsService {

    private static final Logger LOG = LoggerFactory.getLogger(LocationsService.class);

    @Autowired
    private JdbcTemplate db;

    public List<Location> getAll(){
        String sql = "SELECT * FROM locations WHERE deleted_at IS NULL ORDER BY id";

        try {
            return db.query(sql, new LocationRowMapper());
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }

    public List<Location> save(List<Location> locations) {
        if(locations == null || locations.isEmpty()) return locations;
        String insertSql = "INSERT INTO locations (name, currency_id) VALUES (?, ?)";
        String updateSql = "UPDATE locations SET name = ?, currency_id = ? WHERE id = ?";
        List<Location> savedLocations = new ArrayList<>();
        for (Location location : locations) {
            if (location.getId() == null || location.getId() <= 0) {
                db.update(insertSql, location.getName(), location.getCurrencyId());
                Long generatedId = db.queryForObject("SELECT LAST_INSERT_ID()", Long.class);
                location.setId(generatedId);
            } else {
                db.update(updateSql, location.getName(), location.getCurrencyId(), location.getId());
            }
            savedLocations.add(location);
        }
        return savedLocations;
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
            sql = "DELETE FROM locations WHERE id IN (:ids)";
        } else {
            sql = "UPDATE locations SET deleted_at = NOW() WHERE id IN (:ids)";
        }

        Map<String, Object> params = new HashMap<>();
        params.put("ids", ids);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        namedParameterJdbcTemplate.update(sql, params);
    }
}
