package com.mine.planning.mappers;

import com.mine.planning.models.entities.UOM;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

public class UOMRowMapper implements RowMapper<UOM> {
    @Override
    public UOM mapRow(ResultSet rs, int rowNum) throws SQLException {
        UOM uom = new UOM();
        uom.setId(rs.getLong("id"));
        uom.setName(rs.getString("name"));
        uom.setAbbreviation(rs.getString("abbreviation"));
        uom.setDescription(rs.getString("description"));
        return uom;
    }
}
