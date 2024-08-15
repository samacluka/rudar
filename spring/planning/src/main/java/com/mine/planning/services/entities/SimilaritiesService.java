package com.mine.planning.services.entities;

import com.mine.planning.mappers.SimilarityRowMapper;
import com.mine.planning.models.entities.Similarity;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.namedparam.NamedParameterJdbcTemplate;
import org.springframework.stereotype.Service;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.SQLException;
import java.sql.Types;
import java.util.*;

@Service
public class SimilaritiesService {

    private static final Logger LOG = LoggerFactory.getLogger(SimilaritiesService.class);

    @Autowired
    private JdbcTemplate db;

    @Autowired
    private Connection connection;

    public List<Similarity> getByReportId(Long reportId){
        String sql = "SELECT \n" +
                "\ts.id AS similarity_id,\n" +
                "\ts.prompt_id,\n" +
                "\ts.prompt_text,\n" +
                "\ts.hash,\n" +
                "\ts.relatedness,\n" +
                "\tb.id AS block_id,\n" +
                "\tb.page_number,\n" +
                "\tb.text,\n" +
                "\tp.order_number\n" +
                "FROM similarities s\n" +
                "LEFT JOIN blocks b ON b.id = s.block_id\n" +
                "LEFT JOIN prompts p ON p.id = s.prompt_id\n" +
                "WHERE s.deleted_at IS NULL AND b.deleted_at IS NULL AND b.report_id = ?\n" +
                "ORDER BY p.order_number, s.relatedness DESC";

        try {
            return db.query(sql, new Object[]{reportId}, new int[]{Types.BIGINT}, new SimilarityRowMapper());
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }

    public List<Similarity> save(List<Similarity> similarities) {
        if(similarities == null || similarities.isEmpty()) return similarities;
        String insertSql = "INSERT INTO similarities (block_id, prompt_id, prompt_text, hash, relatedness) VALUES (?, ?, ?, ?, ?)";
        String updateSql = "UPDATE similarities SET block_id = ?, prompt_id = ?, prompt_text = ?, hash = ?, relatedness = ? WHERE id = ?";
        List<Similarity> savedSimilaritys = new ArrayList<>();
        for (Similarity similarity : similarities) {
            if (similarity.getId() == null || similarity.getId() <= 0) {
                db.update(insertSql, similarity.getBlockId(), similarity.getPromptId(), similarity.getPromptText(), similarity.getHash(), similarity.getRelatedness());
                // Retrieve the generated id and set it to the prompt object if needed
                Long generatedId = db.queryForObject("SELECT LAST_INSERT_ID()", Long.class);
                similarity.setId(generatedId);
            } else {
                db.update(updateSql, similarity.getBlockId(), similarity.getPromptId(), similarity.getPromptText(), similarity.getHash(), similarity.getRelatedness(), similarity.getId());
            }
            savedSimilaritys.add(similarity);
        }
        return savedSimilaritys;
    }

    public void deleteById(Long id, boolean hard){
        deleteByIds(Collections.singletonList(id), hard);
    }

    public void deleteByIds(List<Long> ids, boolean hard) {
        if(ids == null) return;
        ids = ids.stream().filter(Objects::nonNull).toList();
        if(ids.isEmpty()) return;

        String sql;
        if(hard) {
            sql = "DELETE FROM similarities WHERE id IN (:ids)";
        } else {
            sql = "UPDATE similarities SET deleted_at = NOW() WHERE id IN (:ids)";
        }

        Map<String, Object> params = new HashMap<>();
        params.put("ids", ids);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        namedParameterJdbcTemplate.update(sql, params);
    }

    public void deleteByReportId(long id, boolean hard) {
        String sql;
        if(hard) {
            sql = "DELETE s\n" +
                "FROM similarities s\n" +
                "WHERE s.block_id IN (SELECT b.id FROM blocks b WHERE b.report_id = ?)";
        } else {
            sql = "UPDATE similarities s\n" +
                "SET deleted_at = NOW()\n" +
                "WHERE s.block_id IN (SELECT b.id FROM blocks b WHERE b.report_id = ?)";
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
