package com.mine.planning.services.entities;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.SQLException;

@Service
public class BlockService {

    private static final Logger LOG = LoggerFactory.getLogger(BlockService.class);

    @Autowired
    private Connection connection;

    public void deleteByReportId(long id, boolean hard) {
        String sql;

        if(hard){
            sql = "DELETE FROM blocks WHERE report_id = ?";
        } else {
            sql = "UPDATE blocks SET deleted_at = NOW() WHERE report_id = ?";
        }

        try {
            connection.setAutoCommit(false);
            PreparedStatement statement = connection.prepareStatement(sql);
            statement.setLong(1, id);
            statement.execute();

            connection.commit();
        } catch (SQLException e) {
            LOG.error(e.getMessage());

            try {
                connection.rollback();
            } catch (SQLException rollbackException) {
                LOG.error(rollbackException.getMessage());
            }
        }
    }
}
