package com.mine.planning.repositories;

import com.mine.planning.models.entities.Evaluation;
import com.mine.planning.repositories.base.BTRRepository;
import jakarta.transaction.Transactional;
import org.springframework.data.jpa.repository.Modifying;
import org.springframework.data.jpa.repository.Query;

import java.util.List;

public interface EvaluationsRepository extends BTRRepository<Evaluation> {

    List<Evaluation> findAllByReportIdInAndDeletedAtIsNullOrderByOrderNumberAsc(List<Long> reportIds);

    @Transactional
    @Modifying
    @Query("DELETE FROM Evaluation e WHERE e.expressionId IN :expressionIds")
    void deleteByExpressionIds(List<Long> expressionIds);

    @Transactional
    @Modifying
    @Query("UPDATE Evaluation e SET e.deletedAt = CURRENT_TIMESTAMP WHERE e.id IN :expressionIds")
    void softDeleteByExpressionIds(List<Long> expressionIds);

}
