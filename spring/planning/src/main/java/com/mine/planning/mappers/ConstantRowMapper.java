package com.mine.planning.mappers;

import com.mine.planning.models.entities.Constant;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.mine.planning.utils.RowMapperUtil.*;

public class ConstantRowMapper implements RowMapper<Constant> {
    @Override
    public Constant mapRow(ResultSet rs, int rowNum) throws SQLException {
        Constant constant = new Constant();
        constant.setId(getLong(rs,"id"));
        constant.setVariableName(getString(rs,"variable_name"));
        constant.setDisplayName(getString(rs,"display_name"));
        constant.setShortDescription(getString(rs,"short_description"));
        constant.setValue(getDouble(rs,"value"));
        constant.setUomId(getLong(rs,"uom_id"));
        constant.setOrderNumber(getInt(rs,"order_number"));
        return constant;
    }
}
