package com.mine.planning.mappers;

import com.mine.planning.models.entities.Currency;
import org.springframework.jdbc.core.RowMapper;
import java.sql.ResultSet;
import java.sql.SQLException;

public class CurrencyRowMapper implements RowMapper<Currency> {
    @Override
    public Currency mapRow(ResultSet rs, int rowNum) throws SQLException {
        Currency currency = new Currency();
        currency.setId(rs.getLong("id"));
        currency.setAbbreviation(rs.getString("abbreviation"));
        currency.setName(rs.getString("name"));
        currency.setPrecision(rs.getInt("precision"));
        return currency;
    }
}
