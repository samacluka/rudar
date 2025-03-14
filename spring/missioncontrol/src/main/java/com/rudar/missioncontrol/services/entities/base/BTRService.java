package com.rudar.missioncontrol.services.entities.base;

import com.rudar.missioncontrol.models.entities.base.BTRModel;

import java.util.List;

public interface BTRService<T extends BTRModel> extends BaseService<T> {

    List<T> getByReportId(Long reportId);
    List<T> getNonDeletedByReportId(Long reportId);
    List<T> getByReportIds(List<Long> reportIds);
    List<T> getNonDeletedByReportIds(List<Long> reportIds);
    void deleteByReportId(Long reportId, boolean hard);

}
