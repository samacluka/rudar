package com.mine.planning.repositories;

import com.mine.planning.models.entities.Block;
import com.mine.planning.repositories.base.BaseRepository;
import jakarta.transaction.Transactional;
import org.springframework.data.jpa.repository.Modifying;
import org.springframework.data.jpa.repository.Query;

import java.util.List;

public interface BlocksRepository extends BaseRepository<Block> {

    List<Block> findAllByReportId(Long reportId);
    List<Block> findAllByReportIdAndDeletedAtIsNull(Long reportId);

    @Transactional
    @Modifying
    @Query("DELETE FROM Block b WHERE b.report.id = :reportId")
    void deleteByReportId(Long reportId);

    @Transactional
    @Modifying
    @Query("UPDATE Block b SET b.deletedAt = CURRENT_TIMESTAMP WHERE b.report.id = :reportId")
    void softDeleteByReportId(Long reportId);
}
