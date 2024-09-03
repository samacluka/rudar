package com.mine.planning.services.entities;

import com.mine.planning.config.AppProperties;
import com.mine.planning.mappers.ReportRowMapper;
import com.mine.planning.models.entities.*;
import com.mine.planning.models.filters.QueryConditions;
import com.mine.planning.models.filters.ListQuery;
import com.mine.planning.models.responses.ReportListResponse;
import com.mine.planning.services.communication.RabbitMQSender;
import com.mine.planning.services.storage.interfaces.FileStorageService;
import com.mine.planning.utils.QueryUtil;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.dao.EmptyResultDataAccessException;
import org.springframework.dao.IncorrectResultSizeDataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.namedparam.NamedParameterJdbcTemplate;
import org.springframework.stereotype.Service;
import org.springframework.web.multipart.MultipartFile;

import java.io.IOException;
import java.sql.*;
import java.util.*;
import java.util.function.Function;
import java.util.stream.Collectors;

@Service
public class ReportsService {

    private static final Logger LOG = LoggerFactory.getLogger(ReportsService.class);

    @Autowired
    private JdbcTemplate db;

    @Autowired
    private AppProperties appProperties;

    @Autowired
    private AnswersService answersService;

    @Autowired
    private BlockService blockService;

    @Autowired
    private EvaluationsService evaluationsService;

    @Autowired
    private ReportParametersService reportParametersService;

    @Autowired
    private SimilaritiesService similaritiesService;

    @Autowired
    private RabbitMQSender rabbitMQSender;

    @Autowired
    private FileStorageService fileStorageService;

    public Report getById(long id) {
        String sql = """
                SELECT
                    r.*,
                    rs.name AS report_status_name,
                    rs.description AS report_status_description
                FROM reports r
                LEFT JOIN report_statuses rs ON rs.id = r.report_status_id
                WHERE r.id = ?
                """;

        try {
            return db.queryForObject(sql, new Object[]{id}, new int[]{Types.BIGINT}, new ReportRowMapper());
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return null;
        }
    }

    public Report getByPathAndName(String path, String name){
        if(path == null || name == null) return null;

        String sql = """
                SELECT *
                FROM reports
                WHERE path = ? AND name = ? AND deleted_at IS NULL
                """;

        try {
            return db.queryForObject(sql, new ReportRowMapper(), path, name);
        } catch(EmptyResultDataAccessException e){
            return null;
        } catch(IncorrectResultSizeDataAccessException e) {
            String error = String.format("More than 1 %s/%s file already in database", path, name);
            LOG.error(error);
            throw new RuntimeException(error);
        }
    }

    public List<Report> getByNames(List<String> names) {
        if(names == null) return Collections.emptyList();
        names = names.stream().filter(Objects::nonNull).toList();
        if(names.isEmpty()) return Collections.emptyList();

        String sql = """
                SELECT *
                FROM reports
                WHERE name IN (:names) AND deleted_at IS NULL
                """;

        Map<String, Object> params = new HashMap<>();
        params.put("names", names);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        return namedParameterJdbcTemplate.query(sql, params, new ReportRowMapper());
    }

    public List<Long> getReportIds(ListQuery listQuery){
        QueryConditions queryConditions = QueryUtil.generateQueryConditions(listQuery.getFilterModels(), listQuery.getSortModels(), "", "r.id", " AND ");

        Map<String, Object> queryParams = new HashMap<>(queryConditions.getQueryParams());
        queryParams.put("collision_proof_limit_param", listQuery.getLimit() != null ? listQuery.getLimit() : 50);
        queryParams.put("collision_proof_offset_param", listQuery.getOffset() != null ? listQuery.getOffset() : 0);

        try {
            String reportListSQL = String.format("""
                    SELECT r.id
                    FROM reports r
                    LEFT JOIN report_statuses rs ON rs.id = r.report_status_id
                    LEFT JOIN report_parameters rp ON rp.report_id = r.id
                    LEFT JOIN evaluations e ON e.report_id = r.id
                    WHERE r.deleted_at IS NULL %s
                    GROUP BY r.id
                    ORDER BY %s
                    LIMIT :collision_proof_limit_param
                    OFFSET :collision_proof_offset_param
                    """, queryConditions.getWhereClause(), queryConditions.getOrderBy());

            NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
            return namedParameterJdbcTemplate.queryForList(reportListSQL, queryParams, Long.class);
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return Collections.emptyList();
        }
    }

    public ReportListResponse getReportList(ListQuery listQuery, Boolean includeReportParameters, Boolean includeEvaluations) {
        QueryConditions queryConditions = QueryUtil.generateQueryConditions(listQuery.getFilterModels(), listQuery.getSortModels(), "", "r.id", " AND ");

        Map<String, Object> queryParams = new HashMap<>(queryConditions.getQueryParams());
        queryParams.put("collision_proof_limit_param", listQuery.getLimit() != null ? listQuery.getLimit() : 50);
        queryParams.put("collision_proof_offset_param", listQuery.getOffset() != null ? listQuery.getOffset() : 0);

        try {
            String countSQL = String.format("""
                    SELECT COUNT(DISTINCT r.id)
                    FROM reports r
                    LEFT JOIN report_statuses rs ON rs.id = r.report_status_id
                    LEFT JOIN report_parameters rp ON rp.report_id = r.id
                    LEFT JOIN evaluations e ON e.report_id = r.id
                    WHERE r.deleted_at IS NULL %s
                    """, queryConditions.getWhereClause());

            String reportListSQL = String.format("""
                    SELECT
                        r.*,
                        rs.name AS report_status_name,
                        rs.description AS report_status_description
                    FROM reports r
                    LEFT JOIN report_statuses rs ON rs.id = r.report_status_id
                    LEFT JOIN report_parameters rp ON rp.report_id = r.id
                    LEFT JOIN evaluations e ON e.report_id = r.id
                    WHERE r.deleted_at IS NULL %s
                    GROUP BY r.id
                    ORDER BY %s
                    LIMIT :collision_proof_limit_param
                    OFFSET :collision_proof_offset_param
                    """, queryConditions.getWhereClause(), queryConditions.getOrderBy());

            NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
            Integer totalCount = namedParameterJdbcTemplate.queryForObject(countSQL, queryParams, Integer.class);
            List<Report> reports = namedParameterJdbcTemplate.query(reportListSQL, queryParams, new ReportRowMapper());

            if(!reports.isEmpty() && (includeReportParameters || includeEvaluations)) {
                List<Long> reportIds = reports.stream().map(Report::getId).toList();

                Map<Long, List<ReportParameter>> reportParameterMap = new HashMap<>();
                if(includeReportParameters) {
                    List<ReportParameter> reportParameterList = reportParametersService.getByReportIds(reportIds);
                    reportParameterMap = reportParameterList.stream().collect(Collectors.groupingBy(ReportParameter::getReportId));
                }

                Map<Long, List<Evaluation>> evaluationMap = new HashMap<>();
                if(includeEvaluations) {
                    List<Evaluation> evaluationList = evaluationsService.getByReportIds(reportIds);
                    evaluationMap = evaluationList.stream().collect(Collectors.groupingBy(Evaluation::getReportId));
                }

                for (Report report : reports) {
                    if (includeReportParameters && reportParameterMap.containsKey(report.getId())) {
                        report.setReportParameters(reportParameterMap.get(report.getId())
                                .stream()
                                .filter(rp -> rp.getParameterId() != null)
                                .collect(Collectors.toMap(
                                        ReportParameter::getParameterId,
                                        Function.identity(),
                                        (oldValue, newValue) -> newValue)));
                    }
                    if (includeEvaluations && evaluationMap.containsKey(report.getId())) {
                        report.setEvaluations(evaluationMap.get(report.getId())
                                .stream()
                                .filter(e -> e.getExpressionId() != null)
                                .collect(Collectors.toMap(
                                        Evaluation::getExpressionId,
                                        Function.identity(),
                                        (oldValue, newValue) -> newValue)));
                    }
                }
            }

            return new ReportListResponse(reports, totalCount);
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return new ReportListResponse(Collections.emptyList(), 0); // Return empty list and count 0 on exception
        }
    }

    public List<Report> save(List<Report> reports) {
        if(reports == null || reports.isEmpty()) return Collections.emptyList();
        String insertSql = "INSERT INTO reports (path, name, report_status_id, notes, is_ignored, processing_milliseconds, processing_cost) VALUES (?, ?, ?, ?, ?, ?, ?)";
        String updateSql = "UPDATE reports SET report_status_id = ?, notes = ?, is_ignored = ?, processing_milliseconds = ?, processing_cost = ? WHERE id = ?";

        Long generatedId = null;
        List<Report> savedReports = new ArrayList<>();
        for (Report report : reports) {
            if (report.getId() == null) {
                db.update(insertSql, report.getPath(), report.getName(), report.getReportStatusId(), report.getNotes(), report.getIsIgnored(), report.getProcessingMilliseconds(), report.getProcessingCost());
                // Retrieve the generated id and set it to the prompt object if needed
                generatedId = db.queryForObject("SELECT LAST_INSERT_ID()", Long.class);
                report.setId(generatedId);
            }
            else {
                boolean ignore = report.getIsIgnored() == null ? Boolean.FALSE : report.getIsIgnored();
                db.update(updateSql, report.getReportStatusId(), report.getNotes(), ignore, report.getProcessingMilliseconds(), report.getProcessingCost(), report.getId());
            }

            if (report.getReportParameters() != null && !report.getReportParameters().isEmpty()) {
                if(generatedId != null) {
                    Long finalGeneratedId = generatedId;
                    report.getReportParameters().values().forEach(rp -> rp.setReportId(finalGeneratedId));
                }
                List<ReportParameter> reportParameters = reportParametersService.save(report.getReportParameters().values().stream().toList());
                report.setReportParameters(reportParameters.stream().collect(Collectors.toMap(ReportParameter::getParameterId, Function.identity(), (newValue, oldValue) -> newValue)));
            }

            if (report.getEvaluations() != null && !report.getEvaluations().isEmpty()) {
                if(generatedId != null) {
                    Long finalGeneratedId = generatedId;
                    report.getEvaluations().values().forEach(rp -> rp.setReportId(finalGeneratedId));
                }
                List<Evaluation> reportParameters = evaluationsService.save(report.getEvaluations().values().stream().toList());
                report.setEvaluations(reportParameters.stream().collect(Collectors.toMap(Evaluation::getExpressionId, Function.identity(), (newValue, oldValue) -> newValue)));
            }

            savedReports.add(report);
        }
        return savedReports;
    }

    public Report createNewReport(String directoryPath, String name, Boolean directToProcessing){
        Report report = getByPathAndName(directoryPath, name);

        boolean deleted = Boolean.TRUE;
        if(report == null) {
            report = new Report();
            report.setPath(directoryPath);
            report.setName(name);
        }
        else {
            deleted = deleteById(report.getId(), Boolean.TRUE);
            if(deleted) report.setId(null);
            report.setProcessingMilliseconds(null);
            report.setNotes(null);
        }

        Long status = directToProcessing ? ReportStatus.PROCESSING : ReportStatus.UNPROCESSED;
        report.setReportStatusId(status);
        report.setIsIgnored(Boolean.FALSE);

        if(deleted){
            return save(Collections.singletonList(report)).getFirst();
        }
        return report;
    }

    public String processUploadedPDF(MultipartFile pdf){
        String message = null;

        Report existingReport = getByPathAndName(appProperties.getFileStorageLocation(), pdf.getOriginalFilename());
        if(existingReport != null && ReportStatus.PROCESSING.equals(existingReport.getReportStatusId())){
            message = pdf.getOriginalFilename() + " is already queued to be processed";
        }
        else {
            try {
                String directoryPath = fileStorageService.saveFile(pdf.getOriginalFilename(), pdf.getBytes());
                if(directoryPath == null) {
                    message = "Failed to save report";
                }
                else {
                    processPDF(directoryPath, pdf.getOriginalFilename());
                }
            } catch (IOException e) {
                LOG.error(e.getMessage());
                message = "Failed to send report " + pdf.getOriginalFilename();
            }
        }

        if(message != null) LOG.info(message);
        return message;
    }

    public void processAllPDFs() {
        fileStorageService.forEachPDF((directoryPath, fileName) -> {
            Report existingReport = getByPathAndName(directoryPath, fileName);
            if(existingReport != null) {
                LOG.info(fileName + " already exists in status " + existingReport.getReportStatusId());
                return;
            }

            processPDF(directoryPath, fileName);
        });
    }

    private void processPDF(String directoryPath, String fileName){
        Report report = createNewReport(directoryPath, fileName, Boolean.TRUE);
        if(report == null) {
            LOG.error("Failed to create new report.");
            return;
        }

        rabbitMQSender.processReport(report.getId());
    }

    public Report downloadPDF(Long id){
        Report report = getById(id);
        if(report == null) return null;

        byte[] content = fileStorageService.readFile(report.getName());
        if(content.length == 0) return null;

        report.setContent(content);
        return report;
    }

    public boolean deleteById(long id, boolean hard) {
        answersService.deleteByReportId(id, hard);
        similaritiesService.deleteByReportId(id, hard);
        reportParametersService.deleteByReportId(id, hard);
        evaluationsService.deleteByReportId(id, hard);

        // hard deletion is only used when processing reports
        // therefore we actually want to (soft) delete when we
        // get a request from the frontend for deletion
        if("dev".equals(appProperties.getActiveProfile()) && hard) {
            return Boolean.FALSE;
        }

        blockService.deleteByReportId(id, hard);

        String sql;
        if(hard){
            sql = "DELETE FROM reports WHERE id = :id";
        } else {
            sql = "UPDATE reports SET deleted_at = NOW() WHERE id = :id";
        }

        Map<String, Object> params = new HashMap<>();
        params.put("id", id);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        namedParameterJdbcTemplate.update(sql, params);
        return Boolean.TRUE;
    }

    /* ******************************************************************************* */
    /* *************** MUST GO HERE TO AVOID CIRCULAR DEPENDENCIES ******************* */
    /* ******************************************************************************* */

    public List<Report> evaluate(List<Report> reports){
        if(reports == null || reports.isEmpty()) return reports;
        for(Report report : reports){
            List<Evaluation> evaluations = evaluationsService.evaluateExpressions(report.getId());
            report.setEvaluations(evaluations.stream().collect(Collectors.toMap(Evaluation::getExpressionId, Function.identity(), (oldValue, newValue) -> newValue)));
        }
        return reports;
    }

    public void evaluateAll(ListQuery listQuery){
        int limit = 50;
        int offset = 0;

        List<Long> reportIds;
        do {
            listQuery.setLimit(limit);
            listQuery.setOffset(offset);

            reportIds = getReportIds(listQuery);
            for(Long id : reportIds){
                rabbitMQSender.queueEvaluation(id);
            }

            offset += limit;
        } while(!reportIds.isEmpty());
    }
}
