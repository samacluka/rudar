package com.mine.planning.services.entities;

import com.mine.planning.mappers.ReportRowMapper;
import com.mine.planning.models.entities.*;
import com.mine.planning.models.filters.QueryConditions;
import com.mine.planning.models.filters.ReportListRequest;
import com.mine.planning.models.responses.ReportListResponse;
import com.mine.planning.services.communication.FlaskService;
import com.mine.planning.services.storage.interfaces.FileStorageService;
import com.mine.planning.utils.QueryUtil;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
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
    private Connection connection;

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
    private FlaskService flaskService;

    @Autowired
    private FileStorageService fileStorageService;

    public Report getById(long id) {
        try {
            return db.queryForObject("SELECT id, name FROM reports WHERE id = ?", new Object[]{id}, new int[]{Types.BIGINT}, new ReportRowMapper());
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return null;
        }
    }

    public List<Report> getByNames(List<String> names) {
        if(names == null) return Collections.emptyList();
        names = names.stream().filter(Objects::nonNull).toList();
        if(names.isEmpty()) return Collections.emptyList();
        String sql = "SELECT id, name FROM reports WHERE name IN (:names) AND deleted_at IS NULL";
        Map<String, Object> params = new HashMap<>();
        params.put("names", names);
        NamedParameterJdbcTemplate namedParameterJdbcTemplate = new NamedParameterJdbcTemplate(db);
        return namedParameterJdbcTemplate.query(sql, params, new ReportRowMapper());
    }

    public ReportListResponse getReportList(ReportListRequest reportListRequest, Boolean includeReportParameters, Boolean includeEvaluations) {
        QueryConditions queryConditions = QueryUtil.generateQueryConditions(reportListRequest.getFilterModels(), reportListRequest.getSortModels(), "", "r.id", " AND ");

        Map<String, Object> queryParams = new HashMap<>(queryConditions.getQueryParams());
        queryParams.put("collision_proof_limit_param", reportListRequest.getLimit() != null ? reportListRequest.getLimit() : 50);
        queryParams.put("collision_proof_offset_param", reportListRequest.getOffset() != null ? reportListRequest.getOffset() : 0);

        try {
            String countSQL = String.format("""
                    SELECT COUNT(DISTINCT r.id)
                    FROM reports r
                    LEFT JOIN report_parameters rp ON rp.report_id = r.id
                    LEFT JOIN evaluations e ON e.report_id = r.id
                    WHERE r.deleted_at IS NULL %s
                    """, queryConditions.getWhereClause());

            String reportListSQL = String.format("""
                    SELECT r.*
                    FROM reports r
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
        String insertSql = "INSERT INTO reports (name) VALUES (?)";
//        String updateSql = "UPDATE reports SET name = ? WHERE id = ?";

        Long generatedId = null;
        List<Report> savedReports = new ArrayList<>();
        for (Report report : reports) {
            if (report.getId() == null) {
                db.update(insertSql, report.getName());
                // Retrieve the generated id and set it to the prompt object if needed
                generatedId = db.queryForObject("SELECT LAST_INSERT_ID()", Long.class);
                report.setId(generatedId);
            }
//            else {
//                db.update(updateSql, report.getName(), report.getId());
//            }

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

    public List<Report> evaluate(List<Report> reports){
        if(reports == null || reports.isEmpty()) return reports;
        reports = save(reports);
        for(Report report : reports){
            List<Evaluation> evaluations = evaluationsService.evaluateExpressions(report.getId());
            report.setEvaluations(evaluations.stream().collect(Collectors.toMap(Evaluation::getExpressionId, Function.identity(), (oldValue, newValue) -> newValue)));
        }
        return reports;
    }

    public void evaluateAll(ReportListRequest reportListRequest){
        int limit = 50;
        int offset = 0;
        ReportListResponse reportListResponse;

        List<Report> reports;
        do {
            reportListRequest.setLimit(limit);
            reportListRequest.setOffset(offset);

            reportListResponse = getReportList(reportListRequest, Boolean.FALSE, Boolean.FALSE);
            reports = reportListResponse.getReports();

            for(Report report : reports){
                evaluationsService.evaluateExpressions(report.getId());
            }

            offset += limit;
        } while(!reports.isEmpty());
    }

    public Report createNewReport(String name){
        List<Report> reports = getByNames(Collections.singletonList(name));
        Report report = !reports.isEmpty() ? reports.getFirst() : null;

        if(report == null) {
            report = new Report();
            report.setName(name);
        }
        else {
            this.deleteById(report.getId(), Boolean.TRUE);
            report.setId(null);
        }

        return save(Collections.singletonList(report)).getFirst();
    }

    public void processUploadedPDFs(List<MultipartFile> pdfs){
        for (MultipartFile pdf : pdfs) {
            try {
                boolean saved = fileStorageService.saveFile(pdf.getOriginalFilename(), pdf.getBytes());
                Report report = createNewReport(pdf.getOriginalFilename());
                if(!saved || report == null) {
                    LOG.info("Failed to create report.");
                    return;
                }
                Boolean success = flaskService.processReport(pdf.getOriginalFilename(), report.getId());
                LOG.info("sent report " + pdf.getOriginalFilename() + " to AI service.");
                if(success) evaluationsService.evaluateExpressions(report.getId());
            } catch (IOException e) {
                LOG.error(e.getMessage());
                LOG.info("Failed to send report " + pdf.getOriginalFilename() + " => " + e.getMessage());
            }
        }
    }

    public Report downloadPDF(Long id){
        // get report
        Report report = getById(id);
        if(report == null) return null;

        // Load file as Resource
        byte[] content = fileStorageService.readFile(report.getName());
        if(content.length == 0) return null;

        report.setContent(content);
        return report;
    }

    public void processAllPDFs() {
        fileStorageService.forEachPDF((fileName) -> {
            List<Report> existing = getByNames(Collections.singletonList(fileName));
            if(existing != null && !existing.isEmpty()) {
                LOG.info(fileName + " already exists in the database");
                return;
            }

            Report report = createNewReport(fileName);
            Boolean success = flaskService.processReport(fileName, report.getId());
            LOG.info((success ? "SUCCESS: " : "FAILURE: ") + fileName);
            if(success) evaluationsService.evaluateExpressions(report.getId());
        });
    }

    public void deleteById(long id, boolean hard) {
        answersService.deleteByReportId(id, hard);
        similaritiesService.deleteByReportId(id, hard);
        blockService.deleteByReportId(id, hard);
        reportParametersService.deleteByReportId(id, hard);
        evaluationsService.deleteByReportId(id, hard);

        String sql;
        if(hard){
            sql = "DELETE FROM reports WHERE id = ?";
        } else {
            sql = "UPDATE reports SET deleted_at = NOW() WHERE id = ?";
        }

        try {
            connection.setAutoCommit(false);
            PreparedStatement statement = connection.prepareStatement(sql);
            statement.setLong(1, id);
            statement.execute();

            connection.commit();
        } catch (SQLException e) {
            LOG.error(e.getMessage());

            try {
                connection.rollback();
            } catch (SQLException rollbackException) {
                LOG.error(rollbackException.getMessage());
            }
        }
    }
}
