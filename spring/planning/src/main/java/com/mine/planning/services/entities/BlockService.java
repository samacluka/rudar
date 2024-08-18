package com.mine.planning.services.entities;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

@Service
public class BlockService {

    private static final Logger LOG = LoggerFactory.getLogger(BlockService.class);

    @Autowired
    private JdbcTemplate db;

    public void deleteByReportId(long reportId, boolean hard) {
        String sql;

        if(hard){
            sql = "DELETE FROM blocks WHERE report_id = ?";
        } else {
            sql = "UPDATE blocks SET deleted_at = NOW() WHERE report_id = ?";
        }

        db.update(sql, reportId);
    }
}
