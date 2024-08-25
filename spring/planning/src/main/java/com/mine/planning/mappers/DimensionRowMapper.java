package com.mine.planning.mappers;

import com.mine.planning.models.entities.Dimension;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.mine.planning.utils.RowMapperUtil.*;

public class DimensionRowMapper implements RowMapper<Dimension> {
    @Override
    public Dimension mapRow(ResultSet rs, int rowNum) throws SQLException {
        Dimension dimension = new Dimension();
        dimension.setId(getLong(rs,"id"));
        dimension.setName(getString(rs,"name"));
        dimension.setPintName(getString(rs,"pint_name"));
        dimension.setFromPint(getBoolean(rs, "from_pint"));
        return dimension;
    }
}
