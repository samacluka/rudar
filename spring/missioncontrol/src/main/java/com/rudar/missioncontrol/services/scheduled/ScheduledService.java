package com.rudar.missioncontrol.services.scheduled;

import com.rudar.missioncontrol.config.AppProperties;
import com.rudar.missioncontrol.services.communication.RabbitMQSender;
import com.rudar.missioncontrol.services.entities.AnswersService;
import com.rudar.missioncontrol.services.search.LuceneIndexService;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class ScheduledService {

    private static final Logger LOG = LoggerFactory.getLogger(AnswersService.class);

    @Autowired
    AppProperties appProperties;

    @Autowired
    RabbitMQSender rabbitMQSender;

    @Autowired
    ReportReconciliationService reportReconciliationService;

    @Autowired
    LuceneIndexService luceneIndexService;

    @Scheduled(cron = "0 0 3 * * *")
    public void copyDatabase() {
        LOG.info("Starting database copy cron");
        List<String> targets = appProperties.getTargetDatabases();
        for (String target : targets) {
            rabbitMQSender.copyDB(target);
        }
    }

    @Scheduled(cron = "0 0 4 * * *")
    public void scheduledIndexMaintenance() {
        luceneIndexService.optimizeIndex();
    }

    @Scheduled(cron = "0 0 5 * * *")
    public void filesystemReconciliation() {
        reportReconciliationService.reconcileReports();
    }

}
