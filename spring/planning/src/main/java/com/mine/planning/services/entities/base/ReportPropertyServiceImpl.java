package com.mine.planning.services.entities.base;

import com.mine.planning.models.entities.base.ReportPropertyModel;
import com.mine.planning.repositories.base.ReportPropertyRepository;
import org.springframework.beans.factory.annotation.Autowired;

public abstract class ReportPropertyServiceImpl<T extends ReportPropertyModel, R extends ReportPropertyRepository<T>> extends BaseServiceImpl<T, R> implements ReportPropertyService<T> {

    @Autowired
    protected R repository;

    public void deleteByReportId(Long reportId, boolean hard) {
        if(hard){
            this.repository.deleteByReportId(reportId);
        }
        else {
            this.repository.softDeleteByReportId(reportId);
        }
    }

}

