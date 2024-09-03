package com.mine.planning.services.entities.base;

import com.mine.planning.models.entities.base.BTRModel;

import java.util.List;

public interface BTRService<T extends BTRModel> {

    List<T> getByReportId(Long reportId);
    List<T> getAllNonDeletedByReportId(Long reportId);
    List<T> getByReportIds(List<Long> reportIds);
    void deleteByReportId(Long reportId, boolean hard);

}
