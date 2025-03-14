package com.rudar.missioncontrol.services.entities.base;

import com.rudar.missioncontrol.models.entities.base.BTRModel;
import com.rudar.missioncontrol.repositories.base.BTRRepository;
import org.springframework.beans.factory.annotation.Autowired;

import java.util.List;

public abstract class BTRServiceImpl<T extends BTRModel, R extends BTRRepository<T>>
        extends BaseServiceImpl<T, R>
        implements BTRService<T> {

    @Autowired
    protected R repository;

    public List<T> getByReportId(Long reportId){
        return this.repository.findByReportId(reportId);
    }

    public List<T> getNonDeletedByReportId(Long reportId){
        return this.repository.findByReportIdAndIsDeletedFalse(reportId);
    }

    public List<T> getByReportIds(List<Long> reportIds){
        return this.repository.findByReportIdIn(reportIds);
    }

    public List<T> getNonDeletedByReportIds(List<Long> reportIds){
        return this.repository.findByReportIdInAndIsDeletedFalse(reportIds);
    }

    public List<T> getAllNonDeletedByReportId(Long reportId){
        return this.repository.findByReportId(reportId);
    }

    public void deleteByReportId(Long reportId, boolean hard) {
        if(hard){
            this.repository.deleteByReportId(reportId);
        }
        else {
            this.repository.softDeleteByReportId(reportId);
        }
    }

}

