package com.mine.planning.utils;

import lombok.AccessLevel;
import lombok.NoArgsConstructor;

import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.sql.Date;
import java.sql.ResultSet;
import java.sql.SQLException;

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

    public static Date getDate(ResultSet rs, String field) throws SQLException {
        return rs.getObject(field) != null ? rs.getDate(field) : null;
    }

    public static Integer getInt(ResultSet rs, String field) throws SQLException {
        return rs.getObject(field) != null ? rs.getInt(field) : null;
    }

}
