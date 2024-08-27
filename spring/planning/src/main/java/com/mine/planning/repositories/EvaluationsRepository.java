package com.mine.planning.repositories;

import com.mine.planning.models.entities.Answer;
import com.mine.planning.models.entities.Evaluation;
import com.mine.planning.repositories.base.BaseRepository;
import jakarta.transaction.Transactional;
import org.springframework.data.jpa.repository.Modifying;
import org.springframework.data.jpa.repository.Query;

import java.util.List;

public interface EvaluationsRepository extends BaseRepository<Evaluation> {

    List<Answer> findAllByReportId(Long reportId);
    List<Evaluation> findAllByReportIdAndDeletedAtIsNull(Long reportId);
    List<Evaluation> findAllByReportIdInAndDeletedAtIsNullOrderByOrderNumberAsc(List<Long> reportIds);

    @Transactional
    @Modifying
    @Query("DELETE FROM Evaluation e WHERE e.report.id = :reportId")
    void deleteByReportId(Long reportId);

    @Transactional
    @Modifying
    @Query("UPDATE Evaluation e SET e.deletedAt = CURRENT_TIMESTAMP WHERE e.report.id = :reportId")
    void softDeleteByReportId(Long reportId);

    @Transactional
    @Modifying
    @Query("DELETE FROM Evaluation e WHERE e.expression.id IN :expressionIds")
    void deleteByExpressionIds(List<Long> expressionIds);

    @Transactional
    @Modifying
    @Query("UPDATE Evaluation e SET e.deletedAt = CURRENT_TIMESTAMP WHERE e.id IN :expressionIds")
    void softDeleteByExpressionIds(List<Long> expressionIds);

}
