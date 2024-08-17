package com.mine.planning.services.entities;

import com.mine.planning.mappers.FilterRowMapper;
import com.mine.planning.models.entities.Filter;
import com.mine.planning.models.requests.ReportListRequest;
import com.mine.planning.utils.QueryUtil;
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
public class FiltersService {

    private static final Logger LOG = LoggerFactory.getLogger(FiltersService.class);

    @Autowired
    private JdbcTemplate db;

    public List<Filter> getAll(){
        String sql = "SELECT * FROM filters WHERE deleted_at IS NULL ORDER BY favourite DESC";

        try {
            return db.query(sql, new FilterRowMapper());
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }

    public List<Filter> save(List<Filter> filters) {
        if(filters == null || filters.isEmpty()) return filters;
        String insertSql = "INSERT INTO filters (name, request_json, hash, favourite) VALUES (?, ?, ?, ?)";
        String updateSql = "UPDATE filters SET name = ?, request_json = ?, hash = ?, favourite = ? WHERE id = ?";
        List<Filter> savedFilters = new ArrayList<>();
        for (Filter filter : filters) {
            if (filter.getId() == null || filter.getId() <= 0) {
                db.update(insertSql, filter.getName(), filter.getRequestJson(), filter.getHash(), filter.getFavourite());
                Long generatedId = db.queryForObject("SELECT LAST_INSERT_ID()", Long.class);
                filter.setId(generatedId);
            } else {
                db.update(updateSql, filter.getName(), filter.getRequestJson(), filter.getHash(), filter.getFavourite(), filter.getId());
            }
            savedFilters.add(filter);
        }
        return savedFilters;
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
            sql = "DELETE FROM filters WHERE id IN (:ids)";
        } else {
            sql = "UPDATE filters SET deleted_at = NOW() WHERE id IN (:ids)";
        }

        Map<String, Object> params = new HashMap<>();
        params.put("ids", ids);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        namedParameterJdbcTemplate.update(sql, params);
    }

    public void toggleFavourite(Long id){
        toggleFavourites(Collections.singletonList(id));
    }

    public void toggleFavourites(List<Long> ids) {
        if(ids == null) return;
        ids = ids.stream().filter(Objects::nonNull).toList();
        if(ids.isEmpty()) return;

        String sql = "UPDATE filters SET favourite = NOT favourite WHERE id IN (:ids)";

        Map<String, Object> params = new HashMap<>();
        params.put("ids", ids);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        namedParameterJdbcTemplate.update(sql, params);
    }
}
