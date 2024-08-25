package com.mine.planning.mappers;

import com.mine.planning.models.entities.UOMDimension;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.mine.planning.utils.RowMapperUtil.*;

public class UOMDimensionRowMapper implements RowMapper<UOMDimension> {
    @Override
    public UOMDimension mapRow(ResultSet rs, int rowNum) throws SQLException {
        UOMDimension uomDimension = new UOMDimension();
        uomDimension.setId(getLong(rs,"id"));
        uomDimension.setName(getString(rs,"name"));
        uomDimension.setPintName(getString(rs,"pint_name"));
        uomDimension.setFromPint(getBoolean(rs, "from_pint"));
        return uomDimension;
    }
}
