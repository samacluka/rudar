package com.mine.planning.mappers;

import com.mine.planning.models.entities.UOM;
import com.mine.planning.models.entities.Dimension;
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
        uom.setPintName(getString(rs,"pint_name"));
        uom.setSymbol(getString(rs,"symbol"));
        uom.setPintSymbol(getString(rs,"pint_symbol"));
        uom.setDimensionId(getLong(rs,"dimension_id"));
        uom.setFromPint(getBoolean(rs, "from_pint"));

        Dimension dimension = new Dimension();
        dimension.setId(getLong(rs,"dimension_id"));
        dimension.setName(getString(rs,"dimension_name"));
        dimension.setPintName(getString(rs,"dimension_pint_name"));
        uom.setDimension(dimension);

        return uom;
    }
}
