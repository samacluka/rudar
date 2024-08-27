package com.mine.planning.services.entities;

import com.mine.planning.models.entities.Answer;
import com.mine.planning.repositories.AnswersRepository;
import com.mine.planning.services.entities.base.BaseServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

import java.util.*;

@Service
public class AnswersService extends BaseServiceImpl<Answer, AnswersRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(AnswersService.class);

    public List<Answer> getByReportId(Long reportId){
        return this.repository.findAllByReportIdAndDeletedAtIsNull(reportId);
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
