package com.mine.planning.mappers;

import com.mine.planning.models.entities.UOM;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.mine.planning.utils.RowMapperUtil.*;

public class UOMRowMapper implements RowMapper<UOM> {
    @Override
    public UOM mapRow(ResultSet rs, int rowNum) throws SQLException {
        UOM uom = new UOM();
        uom.setId(getLong(rs,"id"));
        uom.setName(getString(rs,"name"));
        uom.setAbbreviation(getString(rs,"abbreviation"));
        uom.setDescription(getString(rs,"description"));
        return uom;
    }
}
