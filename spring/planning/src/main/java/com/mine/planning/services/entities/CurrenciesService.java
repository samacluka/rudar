package com.mine.planning.services.entities;

import com.mine.planning.mappers.CurrencyRowMapper;
import com.mine.planning.models.entities.Currency;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.namedparam.NamedParameterJdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.*;

@Service
public class CurrenciesService {

    private static final Logger LOG = LoggerFactory.getLogger(CurrenciesService.class);

    @Autowired
    private JdbcTemplate db;

    public List<Currency> getAll(){
        String sql = "SELECT * FROM currencies WHERE deleted_at IS NULL ORDER BY id";

        try {
            return db.query(sql, new CurrencyRowMapper());
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }

    public List<Currency> save(List<Currency> currencies) {
        if(currencies == null || currencies.isEmpty()) return currencies;
        String insertSql = "INSERT INTO currencies (abbreviation, name, precision) VALUES (?, ?, ?)";
        String updateSql = "UPDATE currencies SET abbreviation = ?, name = ?, precision = ? WHERE id = ?";
        List<Currency> savedCurrencies = new ArrayList<>();
        for (Currency currency : currencies) {
            if (currency.getId() == null || currency.getId() <= 0) {
                db.update(insertSql, currency.getAbbreviation(), currency.getName(), currency.getPrecision());
                Long generatedId = db.queryForObject("SELECT LAST_INSERT_ID()", Long.class);
                currency.setId(generatedId);
            } else {
                db.update(updateSql, currency.getAbbreviation(), currency.getName(), currency.getPrecision(), currency.getId());
            }
            savedCurrencies.add(currency);
        }
        return savedCurrencies;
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
            sql = "DELETE FROM currencies WHERE id IN (:ids)";
        } else {
            sql = "UPDATE currencies SET deleted_at = NOW() WHERE id IN (:ids)";
        }

        Map<String, Object> params = new HashMap<>();
        params.put("ids", ids);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        namedParameterJdbcTemplate.update(sql, params);
    }
}
