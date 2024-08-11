package com.mine.planning.mappers;

import com.mine.planning.models.entities.DataType;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

public class DataTypeRowMapper implements RowMapper<DataType> {
    @Override
    public DataType mapRow(ResultSet rs, int rowNum) throws SQLException {
        DataType dataType = new DataType();
        dataType.setId(rs.getLong("id"));
        dataType.setName(rs.getString("name"));
        dataType.setAbbreviation(rs.getString("abbreviation"));
        dataType.setDescription(rs.getString("description"));
        return dataType;
    }
}
