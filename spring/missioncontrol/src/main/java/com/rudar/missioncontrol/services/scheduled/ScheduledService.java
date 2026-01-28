package com.rudar.missioncontrol.services.scheduled;

import com.rudar.missioncontrol.config.AppProperties;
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
    ReplicateData replicateData;

    @Autowired
    ReportReconciliationService reportReconciliationService;

    @Autowired
    LuceneIndexService luceneIndexService;

    @Scheduled(cron = "0 0 3 * * *")
    public void runNightlyTasks() {
        try {
            LOG.info("Starting database copy cron");
            List<String> targets = appProperties.getTargetDatabases();
            for (String target : targets) {
                replicateData.copyDatabase(target);
            }
        } catch (Exception ex) {
            LOG.error("Nightly task failed: copy database", ex);
        } finally {
            LOG.info("Finished database copy cron");
        }

        try {
            LOG.info("Starting index maintenance cron");
            luceneIndexService.optimizeIndex();
        } catch (Exception ex) {
            LOG.error("Nightly task failed: index maintenance", ex);
        } finally {
            LOG.info("Finished index maintenance cron");
        }

        try {
            LOG.info("Starting filesystem reconciliation cron");
            reportReconciliationService.reconcileReports();
        } catch (Exception ex) {
            LOG.error("Nightly task failed: filesystem reconciliation", ex);
        } finally {
            LOG.info("Finished filesystem reconciliation cron");
        }
    }

}
