package com.mine.planning.repositories;

import com.mine.planning.models.entities.Similarity;
import com.mine.planning.repositories.base.BaseRepository;
import jakarta.transaction.Transactional;
import org.springframework.data.jpa.repository.Modifying;
import org.springframework.data.jpa.repository.Query;

public interface SimilaritiesRepository extends BaseRepository<Similarity> {

    @Transactional
    @Modifying
    @Query("DELETE FROM Similarity s WHERE s.report.id = :reportId")
    void deleteByReportId(Long reportId);

    @Transactional
    @Modifying
    @Query("UPDATE Similarity s SET s.deletedAt = CURRENT_TIMESTAMP WHERE s.report.id = :reportId")
    void softDeleteByReportId(Long reportId);

}
