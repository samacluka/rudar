package com.mine.planning.mappers;

import com.mine.planning.models.entities.Constant;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

public class ConstantRowMapper implements RowMapper<Constant> {
    @Override
    public Constant mapRow(ResultSet rs, int rowNum) throws SQLException {
        Constant constant = new Constant();
        constant.setId(rs.getLong("id"));
        constant.setVariableName(rs.getString("variable_name"));
        constant.setDisplayName(rs.getString("display_name"));
        constant.setValue(rs.getDouble("value"));
        constant.setUomId(rs.getLong("uom_id"));
        constant.setOrderNumber(rs.getInt("order_number"));
        return constant;
    }
}
