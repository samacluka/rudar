package com.mine.planning.mappers;

import com.mine.planning.models.entities.Location;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.mine.planning.utils.RowMapperUtil.*;

public class LocationRowMapper implements RowMapper<Location> {
    @Override
    public Location mapRow(ResultSet rs, int rowNum) throws SQLException {
        Location location = new Location();
        location.setId(getLong(rs,"id"));
        location.setName(getString(rs,"name"));
        location.setCurrencyId(getLong(rs,"currency_id"));
        return location;
    }
}
