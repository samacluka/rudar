package com.mine.planning.services.entities;

import com.mine.planning.mappers.CurrencyRowMapper;
import com.mine.planning.mappers.LocationRowMapper;
import com.mine.planning.mappers.UOMRowMapper;
import com.mine.planning.models.Location;
import com.mine.planning.models.Currency;
import com.mine.planning.models.StaticData;
import com.mine.planning.models.UOM;
import com.sun.management.UnixOperatingSystemMXBean;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

import java.util.Collections;
import java.util.List;

@Service
public class StaticDataService {

    private static final Logger LOG = LoggerFactory.getLogger(StaticDataService.class);

    @Autowired
    private JdbcTemplate db;

    public StaticData getStaticData(){
        StaticData staticData = new StaticData();
        staticData.setCurrencies(getCurrencies());
        staticData.setLocations(getLocations());
        staticData.setUoms(getUOMs());
        return staticData;
    }

    public List<Currency> getCurrencies(){
        try {
            return db.query("SELECT * FROM currencies WHERE deleted_at IS NULL ORDER BY id", new CurrencyRowMapper());
        } catch(DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }


    public List<Location> getLocations(){
        try {
            return db.query("SELECT * FROM locations WHERE deleted_at IS NULL ORDER BY id", new LocationRowMapper());
        } catch(DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }

    public List<UOM> getUOMs(){
        try {
            return db.query("SELECT * FROM uoms WHERE deleted_at IS NULL ORDER BY id", new UOMRowMapper());
        } catch(DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }

}
