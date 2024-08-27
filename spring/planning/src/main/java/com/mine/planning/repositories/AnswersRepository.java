package com.mine.planning.repositories;

import com.mine.planning.models.entities.Answer;
import com.mine.planning.repositories.base.BaseRepository;
import jakarta.transaction.Transactional;
import org.springframework.data.jpa.repository.Modifying;
import org.springframework.data.jpa.repository.Query;

import java.util.List;

public interface AnswersRepository extends BaseRepository<Answer> {

    List<Answer> findAllByReportId(Long reportId);
    List<Answer> findAllByReportIdAndDeletedAtIsNull(Long reportId);

    @Transactional
    @Modifying
    @Query("DELETE FROM Answer a WHERE a.report.id = :reportId")
    void deleteByReportId(Long reportId);

    @Transactional
    @Modifying
    @Query("UPDATE Answer a SET a.deletedAt = CURRENT_TIMESTAMP WHERE a.report.id = :reportId")
    void softDeleteByReportId(Long reportId);
}
