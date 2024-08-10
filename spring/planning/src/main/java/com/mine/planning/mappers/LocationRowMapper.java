package com.mine.planning.mappers;

import com.mine.planning.models.entities.Location;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

public class LocationRowMapper implements RowMapper<Location> {
    @Override
    public Location mapRow(ResultSet rs, int rowNum) throws SQLException {
        Location location = new Location();
        location.setId(rs.getLong("id"));
        location.setName(rs.getString("name"));
        location.setCurrencyId(rs.getLong("currency_id"));
        return location;
    }
}
