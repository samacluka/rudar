package com.mine.planning.mappers;

import com.mine.planning.models.entities.Filter;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

import static com.mine.planning.utils.RowMapperUtil.*;

public class FilterRowMapper implements RowMapper<Filter> {
    @Override
    public Filter mapRow(ResultSet rs, int rowNum) throws SQLException {
        Filter filter = new Filter();
        filter.setId(getLong(rs,"id"));
        filter.setName(getString(rs,"name"));
        filter.setRequestJson(getString(rs,"request_json"));
        filter.setHash(getString(rs,"hash"));
        filter.setFavourite(getBoolean(rs,"favourite"));
        return filter;
    }
}
