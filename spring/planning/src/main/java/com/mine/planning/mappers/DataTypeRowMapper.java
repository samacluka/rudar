package com.mine.planning.mappers;

import com.mine.planning.models.entities.DataType;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.mine.planning.utils.RowMapperUtil.*;

public class DataTypeRowMapper implements RowMapper<DataType> {
    @Override
    public DataType mapRow(ResultSet rs, int rowNum) throws SQLException {
        DataType dataType = new DataType();
        dataType.setId(getLong(rs,"id"));
        dataType.setName(getString(rs,"name"));
        dataType.setAbbreviation(getString(rs,"abbreviation"));
        dataType.setDescription(getString(rs,"description"));
        return dataType;
    }
}
