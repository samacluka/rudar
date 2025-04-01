package com.rudar.missioncontrol.repositories;

import com.rudar.missioncontrol.models.entities.ReportParameter;
import com.rudar.missioncontrol.repositories.base.BTRRepository;
import jakarta.transaction.Transactional;
import org.springframework.data.jpa.repository.Modifying;
import org.springframework.data.jpa.repository.Query;

import java.util.List;

public interface ReportParametersRepository extends BTRRepository<ReportParameter> {

    List<ReportParameter> findAllByReportIdInAndIsDeletedFalseOrderByParameterIdAsc(List<Long> reportIds);

    @Transactional
    @Modifying
    @Query("DELETE FROM ReportParameter rp WHERE rp.parameterId IN :parameterIds")
    void deleteByParameterIds(List<Long> parameterIds);

    @Transactional
    @Modifying
    @Query("UPDATE ReportParameter rp SET rp.deletedAt = CURRENT_TIMESTAMP WHERE rp.parameterId IN :parameterIds")
    void softDeleteByParameterIds(List<Long> parameterIds);

}
