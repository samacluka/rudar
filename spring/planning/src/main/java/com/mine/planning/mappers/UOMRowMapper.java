package com.mine.planning.mappers;

import com.mine.planning.models.entities.Prompt;
import com.mine.planning.models.entities.UOM;
import com.mine.planning.models.entities.UOMDimension;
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
        uom.setUomDimensionId(getLong(rs,"uom_dimension_id"));
        uom.setFromPint(getBoolean(rs, "from_pint"));

        UOMDimension uomDimension = new UOMDimension();
        uomDimension.setId(getLong(rs,"uom_dimension_id"));
        uomDimension.setName(getString(rs,"uom_dimension_name"));
        uomDimension.setPintName(getString(rs,"uom_dimension_pint_name"));
        uom.setUomDimension(uomDimension);

        return uom;
    }
}
