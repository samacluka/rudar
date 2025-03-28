package com.rudar.missioncontrol.services.entities;

import com.rudar.missioncontrol.mappers.BlockRowMapper;
import com.rudar.missioncontrol.models.entities.Block;
import com.rudar.missioncontrol.repositories.BlocksRepository;
import com.rudar.missioncontrol.services.entities.base.BTRServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

import java.sql.Types;
import java.util.Collections;
import java.util.List;

@Service
public class BlockService extends BTRServiceImpl<Block, BlocksRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(BlockService.class);

    @Autowired
    private JdbcTemplate db;

    public List<Block> getNonDeletedByReportId(Long reportId){
        String sql = """
            SELECT b.*,
            (b.embedding_768 IS NOT NULL 
            OR b.embedding_1024 IS NOT NULL
            OR b.embedding_4096 IS NOT NULL) AS has_embedding
            FROM blocks b
            WHERE b.report_id = ? AND b.is_deleted = 0
            ORDER BY b.page_number ASC
            """;

        try {
            return db.query(sql, new Object[]{reportId}, new int[]{Types.BIGINT}, new BlockRowMapper());
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }

}
