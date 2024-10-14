package com.mine.planning.services.entities;

import com.mine.planning.mappers.BlockRowMapper;
import com.mine.planning.mappers.ReportRowMapper;
import com.mine.planning.models.entities.Block;
import com.mine.planning.models.entities.Report;
import com.mine.planning.repositories.BlocksRepository;
import com.mine.planning.services.entities.base.BTRServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

import java.sql.Types;
import java.util.List;

@Service
public class BlockService extends BTRServiceImpl<Block, BlocksRepository>  {

    private static final Logger LOG = LoggerFactory.getLogger(BlockService.class);

    @Autowired
    private JdbcTemplate db;

    public List<Block> getNonDeletedByReportId(Long reportId){
        String sql = """
            SELECT b.*,
            b.embedding IS NOT NULL AS has_embedding
            FROM blocks b
            WHERE b.report_id = ? AND b.deleted_at IS NULL
            ORDER BY b.page_number ASC
            """;

        try {
            return db.query(sql, new Object[]{reportId}, new int[]{Types.BIGINT}, new BlockRowMapper());
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return null;
        }
    }

}
