package com.mine.planning.mappers;

import com.mine.planning.models.entities.Currency;
import org.springframework.jdbc.core.RowMapper;
import java.sql.ResultSet;
import java.sql.SQLException;

import static com.mine.planning.utils.RowMapperUtil.*;

public class CurrencyRowMapper implements RowMapper<Currency> {
    @Override
    public Currency mapRow(ResultSet rs, int rowNum) throws SQLException {
        Currency currency = new Currency();
        currency.setId(getLong(rs,"id"));
        currency.setAbbreviation(getString(rs,"abbreviation"));
        currency.setName(getString(rs,"name"));
        currency.setPrecision(getInt(rs,"precision"));
        return currency;
    }
}
