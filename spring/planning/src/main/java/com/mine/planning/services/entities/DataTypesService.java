package com.mine.planning.services.entities;

import com.mine.planning.mappers.DataTypeRowMapper;
import com.mine.planning.models.entities.DataType;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.namedparam.NamedParameterJdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.*;

@Service
public class DataTypesService {

    private static final Logger LOG = LoggerFactory.getLogger(DataTypesService.class);

    @Autowired
    private JdbcTemplate db;

    public List<DataType> getAll(){
        String sql = "SELECT * FROM data_types WHERE deleted_at IS NULL ORDER BY id";

        try {
            return db.query(sql, new DataTypeRowMapper());
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }

    public List<DataType> save(List<DataType> dataTypes) {
        if(dataTypes == null || dataTypes.isEmpty()) return dataTypes;
        String insertSql = "INSERT INTO data_types (name, abbreviation, description) VALUES (?, ?, ?)";
        String updateSql = "UPDATE data_types SET name = ?, abbreviation = ?, description = ? WHERE id = ?";
        List<DataType> savedDataTypes = new ArrayList<>();
        for (DataType dataType : dataTypes) {
            if (dataType.getId() == null || dataType.getId() <= 0) {
                db.update(insertSql, dataType.getName(), dataType.getAbbreviation(), dataType.getDescription());
                Long generatedId = db.queryForObject("SELECT LAST_INSERT_ID()", Long.class);
                dataType.setId(generatedId);
            } else {
                db.update(updateSql, dataType.getName(), dataType.getAbbreviation(), dataType.getDescription(), dataType.getId());
            }
            savedDataTypes.add(dataType);
        }
        return savedDataTypes;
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
            sql = "DELETE FROM data_types WHERE id IN (:ids)";
        } else {
            sql = "UPDATE data_types SET deleted_at = NOW() WHERE id IN (:ids)";
        }

        Map<String, Object> params = new HashMap<>();
        params.put("ids", ids);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        namedParameterJdbcTemplate.update(sql, params);
    }
}
