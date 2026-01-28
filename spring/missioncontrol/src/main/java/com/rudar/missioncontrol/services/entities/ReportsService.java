package com.rudar.missioncontrol.services.entities;

import com.rudar.missioncontrol.config.AppProperties;
import com.rudar.missioncontrol.mappers.ReportRowMapper;
import com.rudar.missioncontrol.models.entities.Evaluation;
import com.rudar.missioncontrol.models.entities.Report;
import com.rudar.missioncontrol.models.entities.ReportParameter;
import com.rudar.missioncontrol.models.filters.ListQuery;
import com.rudar.missioncontrol.models.filters.QueryConditions;
import com.rudar.missioncontrol.models.responses.ListResponse;
import com.rudar.missioncontrol.services.storage.LocalFileStorageService;
import org.springframework.core.io.Resource;
import com.rudar.missioncontrol.utils.QueryUtil;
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
import java.sql.Types;
import java.util.*;
import java.util.stream.Collectors;

@Service
public class ReportsService {

    private static final Logger LOG = LoggerFactory.getLogger(ReportsService.class);

    @Autowired
    private JdbcTemplate db;

    @Autowired
    private AppProperties appProperties;

    @Autowired
    private EvaluationsService evaluationsService;

    @Autowired
    private ReportParametersService reportParametersService;

    @Autowired
    private LocalFileStorageService fileStorageService;

    public Report getById(long id) {
        String sql = """
                SELECT *
                FROM reports r
                WHERE id = ?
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
                WHERE path = ? AND name = ? AND is_deleted = 0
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
                WHERE name IN (:names) AND is_deleted = 0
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
                    LEFT JOIN report_parameters rp ON rp.report_id = r.id
                    LEFT JOIN evaluations e ON e.report_id = r.id
                    WHERE r.is_deleted = 0 %s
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

    public ListResponse<Report> getReportList(ListQuery listQuery, Boolean includeReportParameters, Boolean includeEvaluations) {
        QueryConditions queryConditions = QueryUtil.generateQueryConditions(listQuery.getFilterModels(), listQuery.getSortModels(), "", "r.id", " AND ");

        Map<String, Object> queryParams = new HashMap<>(queryConditions.getQueryParams());
        queryParams.put("collision_proof_limit_param", listQuery.getLimit() != null ? listQuery.getLimit() : 50);
        queryParams.put("collision_proof_offset_param", listQuery.getOffset() != null ? listQuery.getOffset() : 0);

        try {
            String countSQL = String.format("""
                    SELECT COUNT(DISTINCT r.id)
                    FROM reports r
                    LEFT JOIN report_parameters rp ON rp.report_id = r.id
                    LEFT JOIN evaluations e ON e.report_id = r.id
                    WHERE r.is_deleted = 0 %s
                    """, queryConditions.getWhereClause());

            String reportListSQL = String.format("""
                    SELECT r.*
                    FROM reports r
                    LEFT JOIN report_parameters rp ON rp.report_id = r.id
                    LEFT JOIN evaluations e ON e.report_id = r.id
                    WHERE r.is_deleted = 0 %s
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
                        report.setReportParametersMap(reportParameterMap.get(report.getId()));
                    }
                    if (includeEvaluations && evaluationMap.containsKey(report.getId())) {
                        report.setEvaluationsMap(evaluationMap.get(report.getId()));
                    }
                }
            }

            return new ListResponse<Report>(reports, totalCount);
        } catch (DataAccessException e) {
            LOG.error(e.getMessage());
            return new ListResponse<Report>(Collections.emptyList(), 0); // Return empty list and count 0 on exception
        }
    }

    public List<Report> save(List<Report> reports) {
        if(reports == null || reports.isEmpty()) return Collections.emptyList();
        String insertSql = "INSERT INTO reports (path, name, is_ignored, notes) VALUES (?, ?, ?, ?)";
        String updateSql = "UPDATE reports SET is_ignored = ?, notes = ? WHERE id = ?";

        Long generatedId = null;
        List<Report> savedReports = new ArrayList<>();
        for (Report report : reports) {
            if (report.getId() == null) {
                db.update(insertSql, report.getPath(), report.getName(), report.getIsIgnored(), report.getNotes());
                // Retrieve the generated id and set it to the prompt object if needed
                generatedId = db.queryForObject("SELECT LAST_INSERT_ID()", Long.class);
                report.setId(generatedId);
            }
            else {
                boolean ignore = report.getIsIgnored() == null ? Boolean.FALSE : report.getIsIgnored();
                db.update(updateSql, ignore, report.getNotes(), report.getId());
            }

            if (report.getReportParameters() != null && !report.getReportParameters().isEmpty()) {
                if(generatedId != null) {
                    Long finalGeneratedId = generatedId;
                    report.getReportParameters().values().forEach(rp -> rp.setReportId(finalGeneratedId));
                }
                List<ReportParameter> reportParameters = reportParametersService.save(report.getReportParameters().values().stream().toList());
                report.setReportParametersMap(reportParameters);
            }

            if (report.getEvaluations() != null && !report.getEvaluations().isEmpty()) {
                if(generatedId != null) {
                    Long finalGeneratedId = generatedId;
                    report.getEvaluations().values().forEach(rp -> rp.setReportId(finalGeneratedId));
                }
                List<Evaluation> reportParameters = evaluationsService.save(report.getEvaluations().values().stream().toList());
                report.setEvaluationsMap(reportParameters);
            }

            savedReports.add(report);
        }
        return savedReports;
    }

    public void createNewReport(String directoryPath, String name){
        Report report = new Report();
        report.setPath(directoryPath);
        report.setName(name);
        report.setIsIgnored(Boolean.FALSE);
        save(Collections.singletonList(report));
    }

    public String processUploadedPDF(MultipartFile pdf){
        String message = null;

        Report existingReport = getByPathAndName(appProperties.getFileStorageLocation(), pdf.getOriginalFilename());
        if(existingReport != null){
            message = pdf.getOriginalFilename() + " already exists";
        }
        else if(appProperties.getFileStorageLocation() == null) {
            message = "No file storage location defined";
        }
        else if(pdf.getOriginalFilename() == null) {
            message = "The PDF file nme could not be read";
        }
        else {
            try {
                String directoryPath = fileStorageService.saveFile(pdf.getOriginalFilename(), pdf.getBytes());
                if(directoryPath == null) {
                    message = "Failed to save report";
                }
                else {
                    createNewReport(directoryPath, pdf.getOriginalFilename());
                }
            } catch (IOException e) {
                LOG.error(e.getMessage());
                message = "Failed to send report " + pdf.getOriginalFilename();
            }
        }

        if(message != null) LOG.info(message);
        return message;
    }

    public Resource loadReportResource(Report report) {
        if (report == null || report.getName() == null) {
            return null;
        }

        return fileStorageService.loadFileAsResource(report.getName());
    }

    public void deleteById(long id, boolean hard) {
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
    }

}
