package com.rudar.missioncontrol.repositories.base;

import com.rudar.missioncontrol.models.entities.base.BaseModel;
import jakarta.transaction.Transactional;
import org.springframework.data.jpa.repository.Modifying;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.NoRepositoryBean;

import java.util.List;

@NoRepositoryBean
public interface BTRRepository<T extends BaseModel> extends BaseRepository<T> {

    List<T> findByReportId(Long reportId);
    List<T> findByReportIdAndIsDeletedFalse(Long reportId);

    List<T> findByReportIdIn(List<Long> reportIds);
    List<T> findByReportIdInAndIsDeletedFalse(List<Long> reportIds);

    @Transactional
    @Modifying
    @Query("DELETE FROM #{#entityName} e WHERE e.reportId = :reportId")
    void deleteByReportId(Long reportId);

    @Transactional
    @Modifying
    @Query("UPDATE #{#entityName} e SET e.deletedAt = CURRENT_TIMESTAMP WHERE e.reportId = :reportId")
    void softDeleteByReportId(Long reportId);

}

