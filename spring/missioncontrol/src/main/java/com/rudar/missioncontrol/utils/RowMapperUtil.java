package com.rudar.missioncontrol.utils;

import lombok.AccessLevel;
import lombok.NoArgsConstructor;

import java.sql.Date;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.time.LocalDateTime;

@NoArgsConstructor(access = AccessLevel.PRIVATE)
public class RowMapperUtil {

    public static Boolean getBoolean(ResultSet rs, String field) throws SQLException  {
        return rs.getObject(field) != null ? rs.getBoolean(field) : null;
    }

    public static Double getDouble(ResultSet rs, String field) throws SQLException {
        return rs.getObject(field) != null ? rs.getDouble(field) : null;
    }

    public static Long getLong(ResultSet rs, String field) throws SQLException {
        return rs.getObject(field) != null ? rs.getLong(field) : null;
    }

    public static String getString(ResultSet rs, String field) throws SQLException {
        return rs.getObject(field) != null ? rs.getString(field) : null;
    }

    public static LocalDateTime getLocalDateTime(ResultSet rs, String field) throws SQLException {
        return rs.getObject(field) != null ? rs.getObject(field, LocalDateTime.class) : null;
    }

    public static Date getDate(ResultSet rs, String field) throws SQLException {
        return rs.getObject(field) != null ? rs.getDate(field) : null;
    }

    public static Integer getInt(ResultSet rs, String field) throws SQLException {
        return rs.getObject(field) != null ? rs.getInt(field) : null;
    }

}
