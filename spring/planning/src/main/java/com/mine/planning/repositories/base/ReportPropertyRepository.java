package com.mine.planning.repositories.base;

import com.mine.planning.models.entities.Answer;
import com.mine.planning.models.entities.base.BaseModel;
import jakarta.transaction.Transactional;
import org.springframework.data.jpa.repository.Modifying;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.NoRepositoryBean;

import java.util.List;

@NoRepositoryBean
public interface ReportPropertyRepository<T extends BaseModel> extends BaseRepository<T> {

    List<Answer> findAllByReportId(Long reportId);
    List<Answer> findAllByReportIdAndDeletedAtIsNull(Long reportId);

    @Transactional
    @Modifying
    @Query("DELETE FROM #{#entityName} e WHERE e.reportId = :reportId")
    void deleteByReportId(Long reportId);

    @Transactional
    @Modifying
    @Query("UPDATE #{#entityName} e SET e.deletedAt = CURRENT_TIMESTAMP WHERE e.reportId = :reportId")
    void softDeleteByReportId(Long reportId);

}

