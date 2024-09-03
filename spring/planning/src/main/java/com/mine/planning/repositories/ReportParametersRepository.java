package com.mine.planning.repositories;

import com.mine.planning.models.entities.ReportParameter;
import com.mine.planning.repositories.base.BTRRepository;
import jakarta.transaction.Transactional;
import org.springframework.data.jpa.repository.Modifying;
import org.springframework.data.jpa.repository.Query;

import java.util.List;

public interface ReportParametersRepository extends BTRRepository<ReportParameter> {

    List<ReportParameter> findAllByReportIdInAndDeletedAtIsNullOrderByParameterIdAsc(List<Long> reportIds);
    List<ReportParameter> findAllByReportIdAndDataTypeIdAndNumberValueIsNotNull(Long reportId, Long dataTypeId);

    @Transactional
    @Modifying
    @Query("DELETE FROM ReportParameter rp WHERE rp.parameterId IN :parameterIds")
    void deleteByParameterIds(List<Long> parameterIds);

    @Transactional
    @Modifying
    @Query("UPDATE ReportParameter rp SET rp.deletedAt = CURRENT_TIMESTAMP WHERE rp.parameterId IN :parameterIds")
    void softDeleteByParameterIds(List<Long> parameterIds);

}
