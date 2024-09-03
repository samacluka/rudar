package com.mine.planning.services.entities.base;

import com.mine.planning.models.entities.base.ReportPropertyModel;

public interface ReportPropertyService<T extends ReportPropertyModel> {

    void deleteByReportId(Long reportId, boolean hard);

}
