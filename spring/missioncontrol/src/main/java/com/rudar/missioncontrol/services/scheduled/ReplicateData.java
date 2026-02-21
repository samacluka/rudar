package com.rudar.missioncontrol.services.scheduled;

import com.rudar.missioncontrol.config.AppProperties;
import com.rudar.missioncontrol.models.entities.DataType;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

import javax.sql.DataSource;
import java.sql.Connection;
import java.sql.SQLException;
import java.sql.Statement;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;

@Service
public class ReplicateData {

    private static final Logger LOG = LoggerFactory.getLogger(ReplicateData.class);

    private static final String TABLE_NAME_DELIMITER = "#table_name#";
    private static final String VALUE_COLUMN_DELIMITER = "#value_column#";
    private static final String FK_DELIMITER = "#FK_Value#";

    @Autowired
    private AppProperties appProperties;

    @Autowired
    private JdbcTemplate db;

    @Autowired
    private DataSource dataSource;

    public void copyDatabase() {
        String target = appProperties.getSupersetDatabase();
        if (target == null || target.isBlank()) {
            LOG.error("Missing target database for replication");
            return;
        }

        String source = appProperties.getSpringDatabase();
        if (source == null || source.isBlank()) {
            LOG.error("Missing source database for replication");
            return;
        }

        List<Map<String, Object>> expressions = getExistingExpressions(source);
        List<Map<String, Object>> parameters = getExistingParameters(source);

        Map<String, Map<String, Object>> expressionsMap = mapByVariableName(expressions);
        Map<String, Map<String, Object>> parametersMap = mapByVariableName(parameters);

        Set<String> desiredTables = new HashSet<>();
        desiredTables.addAll(expressionsMap.keySet());
        desiredTables.addAll(parametersMap.keySet());

        Set<String> permanentTables = Set.of("reports", "parameters", "expressions", "parameter_results", "expression_results");
        Set<String> existingTables = new HashSet<>(fetchTableNames(target));
        existingTables.removeAll(permanentTables);

        Set<String> tablesToCreate = new HashSet<>(desiredTables);
        tablesToCreate.removeAll(existingTables);

        Set<String> tablesToDelete = new HashSet<>(existingTables);
        tablesToDelete.removeAll(desiredTables);

        List<String> initQueries = getInitTargetDatabaseQueries(target, tablesToCreate, tablesToDelete, parametersMap, expressionsMap);
        List<String> copyQueries = getCopySourceDataToTargetQueries(source, target);

        executeQueries(initQueries, copyQueries);
    }

    private List<Map<String, Object>> getExistingParameters(String source) {
        String sql = String.format("SELECT * FROM `%s`.`parameters`", source);
        List<Map<String, Object>> results = db.queryForList(sql);
        for (Map<String, Object> row : results) {
            Object variableName = row.get("variable_name");
            if (variableName instanceof String name) {
                row.put("variable_name", camelToSnake(name));
            }
        }
        return results;
    }

    private List<Map<String, Object>> getExistingExpressions(String source) {
        String sql = String.format("SELECT * FROM `%s`.`expressions`", source);
        List<Map<String, Object>> results = db.queryForList(sql);
        for (Map<String, Object> row : results) {
            Object variableName = row.get("variable_name");
            if (variableName instanceof String name) {
                row.put("variable_name", camelToSnake(name));
            }
        }
        return results;
    }

    private List<String> fetchTableNames(String database) {
        String sql = String.format("SHOW TABLES FROM `%s`", database);
        List<Map<String, Object>> rows = db.queryForList(sql);
        List<String> tables = new ArrayList<>();
        for (Map<String, Object> row : rows) {
            if (row.isEmpty()) {
                continue;
            }
            Object value = row.values().iterator().next();
            if (value != null) {
                tables.add(value.toString());
            }
        }
        return tables;
    }

    private Map<String, Map<String, Object>> mapByVariableName(List<Map<String, Object>> records) {
        Map<String, Map<String, Object>> map = new HashMap<>();
        for (Map<String, Object> record : records) {
            Object variableName = record.get("variable_name");
            if (variableName != null) {
                map.put(variableName.toString(), record);
            }
        }
        return map;
    }

    private String camelToSnake(String input) {
        if (input == null) {
            return null;
        }
        return input.replaceAll("(?<!^)(?=[A-Z])", "_").toLowerCase();
    }

    private void executeQueries(List<String> initQueries, List<String> copyQueries) {
        try (Connection connection = dataSource.getConnection(); Statement statement = connection.createStatement()) {
            connection.setAutoCommit(false);
            for (String query : initQueries) {
                statement.execute(query);
            }
            for (String query : copyQueries) {
                statement.execute(query);
            }
            connection.commit();
        } catch (SQLException e) {
            LOG.error("Failed to execute replication queries", e);
        }
    }

    private List<String> getInitTargetDatabaseQueries(
        String target,
        Set<String> tablesToCreate,
        Set<String> tablesToDelete,
        Map<String, Map<String, Object>> parametersMap,
        Map<String, Map<String, Object>> expressionsMap
    ) {
        List<String> queries = new ArrayList<>();

        String createTargetDb = String.format("CREATE DATABASE IF NOT EXISTS `%s`;", target);
        String createReportsTable = String.format("""
            CREATE TABLE IF NOT EXISTS `%s`.`reports` (
                `id` bigint(20) unsigned NOT NULL,
                `name` varchar(100) NOT NULL,
            PRIMARY KEY (`id`)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
            """, target);

        String createParametersTable = String.format("""
            CREATE TABLE IF NOT EXISTS `%s`.`parameters` (
                `id` bigint(20) unsigned NOT NULL,
                `variable_name` varchar(75) DEFAULT NULL,
                `display_name` varchar(100) DEFAULT NULL,
                `short_description` varchar(250) DEFAULT NULL,
                `data_type` varchar(50) DEFAULT NULL,
                `unit_name` varchar(100) DEFAULT NULL,
                `unit_symbol` varchar(50) DEFAULT NULL,
                `dimension_name` varchar(100) DEFAULT NULL,
            PRIMARY KEY (`id`) USING BTREE,
            UNIQUE KEY `variable_name` (`variable_name`) USING BTREE
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
            """, target);

        String createExpressionsTable = String.format("""
            CREATE TABLE IF NOT EXISTS `%s`.`expressions` (
                `id` bigint(20) unsigned NOT NULL,
                `variable_name` varchar(75) DEFAULT NULL,
                `display_name` varchar(100) DEFAULT NULL,
                `short_description` varchar(250) DEFAULT NULL,
                `expression` TEXT NULL DEFAULT NULL COLLATE 'utf8mb4_general_ci',
                `unit_name` varchar(100) DEFAULT NULL,
                `unit_symbol` varchar(50) DEFAULT NULL,
            PRIMARY KEY (`id`) USING BTREE,
            UNIQUE KEY `variable_name` (`variable_name`) USING BTREE
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
            """, target);

        String createParameterResultsTable = String.format("""
            CREATE TABLE IF NOT EXISTS `%s`.`parameter_results` (
                `id` bigint(20) unsigned NOT NULL,
                `report_id` bigint(20) unsigned NOT NULL,
                `parameter_id` bigint(20) unsigned NOT NULL,
                `date_value` TIMESTAMP NULL DEFAULT NULL,
                `string_value` VARCHAR(250) NULL DEFAULT NULL COLLATE 'utf8mb4_general_ci',
                `number_value` DECIMAL(50,20) NULL DEFAULT NULL,
                `boolean_value` TINYINT UNSIGNED NULL DEFAULT NULL,
            PRIMARY KEY (`id`) USING BTREE,
            KEY `report_id` (`report_id`) USING BTREE,
            KEY `parameter_id` (`parameter_id`) USING BTREE,
            INDEX `date_value` (`date_value`) USING BTREE,
            INDEX `string_value` (`string_value`) USING BTREE,
            INDEX `number_value` (`number_value`) USING BTREE,
            INDEX `boolean_value` (`boolean_value`) USING BTREE,
            CONSTRAINT `FK_parameter_results_parameter` FOREIGN KEY (`parameter_id`) REFERENCES `parameters` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION,
            CONSTRAINT `FK_parameter_results_report` FOREIGN KEY (`report_id`) REFERENCES `reports` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
            """, target);

        String createExpressionResultsTable = String.format("""
            CREATE TABLE IF NOT EXISTS `%s`.`expression_results` (
                `id` bigint(20) unsigned NOT NULL,
                `report_id` bigint(20) unsigned NOT NULL,
                `expression_id` bigint(20) unsigned NOT NULL,
                `data_type_id` tinyint(3) unsigned NOT NULL,
                `date_value` TIMESTAMP NULL DEFAULT NULL,
                `string_value` VARCHAR(250) NULL DEFAULT NULL COLLATE 'utf8mb4_general_ci',
                `number_value` DECIMAL(50,20) NULL DEFAULT NULL,
                `boolean_value` TINYINT UNSIGNED NULL DEFAULT NULL,
            PRIMARY KEY (`id`) USING BTREE,
            KEY `report_id` (`report_id`) USING BTREE,
            KEY `expression_id` (`expression_id`) USING BTREE,
            INDEX `date_value` (`date_value`) USING BTREE,
            INDEX `string_value` (`string_value`) USING BTREE,
            INDEX `number_value` (`number_value`) USING BTREE,
            INDEX `boolean_value` (`boolean_value`) USING BTREE,
            CONSTRAINT `FK_expression_results_expression` FOREIGN KEY (`expression_id`) REFERENCES `expressions` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION,
            CONSTRAINT `FK_expression_results_report` FOREIGN KEY (`report_id`) REFERENCES `reports` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
            """, target);

        String createParameterResultsViews = String.format("""
            CREATE OR REPLACE VIEW `%s`.`%s` AS
            SELECT
                `id`,
                `report_id`,
                `parameter_id`,
            %s
            FROM `%s`.`parameter_results` AS ter
            WHERE ter.`parameter_id` = %s
            """, target, TABLE_NAME_DELIMITER, VALUE_COLUMN_DELIMITER, target, FK_DELIMITER);

        String createExpressionResultsViews = String.format("""
            CREATE OR REPLACE VIEW `%s`.`%s` AS
            SELECT
                `id`,
                `report_id`,
                `expression_id`,
            %s
            FROM `%s`.`expression_results` AS ter
            WHERE ter.`expression_id` = %s
            """, target, TABLE_NAME_DELIMITER, VALUE_COLUMN_DELIMITER, target, FK_DELIMITER);

        String dropView = String.format("DROP VIEW IF EXISTS `%s`.`%s`;", target, TABLE_NAME_DELIMITER);

        queries.add(createTargetDb);
        queries.add(createReportsTable);
        queries.add(createParametersTable);
        queries.add(createExpressionsTable);
        queries.add(createParameterResultsTable);
        queries.add(createExpressionResultsTable);

        for (String table : tablesToCreate) {
            String sql;
            if (parametersMap.containsKey(table)) {
                Map<String, Object> parameter = parametersMap.get(table);
                String valueColumn = resolveValueColumn(parameter);
                sql = createParameterResultsViews
                    .replace(TABLE_NAME_DELIMITER, table)
                    .replace(FK_DELIMITER, String.valueOf(parameter.get("id")))
                    .replace(VALUE_COLUMN_DELIMITER, valueColumn);
            } else if (expressionsMap.containsKey(table)) {
                Map<String, Object> expression = expressionsMap.get(table);
                String valueColumn = resolveValueColumn(expression);
                sql = createExpressionResultsViews
                    .replace(TABLE_NAME_DELIMITER, table)
                    .replace(FK_DELIMITER, String.valueOf(expression.get("id")))
                    .replace(VALUE_COLUMN_DELIMITER, valueColumn);
            } else {
                continue;
            }
            queries.add(sql);
        }

        for (String table : tablesToDelete) {
            queries.add(dropView.replace(TABLE_NAME_DELIMITER, table));
        }

        return queries;
    }

    private String resolveValueColumn(Map<String, Object> parameter) {
        Object typeIdObj = parameter.get("data_type_id");
        long typeId = typeIdObj instanceof Number number ? number.longValue() : -1L;
        if(typeId == DataType.STRING) return "`string_value` AS `value`";
        else if(typeId == DataType.DATE) return "`date_value` AS `value`";
        else if(typeId == DataType.NUMBER) return "`number_value` AS `value`";
        else if(typeId == DataType.BOOLEAN) return "`boolean_value` AS `value`";
        else throw new IllegalArgumentException("Missing data type for parameter: " + parameter);
    }

    private List<String> getCopySourceDataToTargetQueries(String source, String target) {
        List<String> queries = new ArrayList<>();

        String insertReports = String.format("""
            INSERT INTO `%s`.`reports`
            SELECT `id`, `name`
            FROM `%s`.`reports` AS r
            WHERE r.`is_deleted` = 0
            ON DUPLICATE KEY UPDATE
                `id` = VALUES(`id`),
                `name` = VALUES(`name`);
            """, target, source);

        String deleteReports = String.format("""
            DELETE tr
            FROM `%s`.`reports` AS tr
            LEFT JOIN `%s`.`reports` AS sr
                ON sr.`id` = tr.`id` AND sr.`is_deleted` = 0
            WHERE sr.`id` IS NULL;
            """, target, source);

        String insertParameters = String.format("""
            INSERT INTO `%s`.`parameters`
            SELECT
                sp.`id`,
                sp.`variable_name`,
                sp.`display_name`,
                sp.`short_description`,
                sdt.name AS data_type,
                su.name AS unit_name,
                su.symbol AS unit_symbol,
                sd.name AS dimension_name
            FROM `%s`.`parameters` AS sp
            LEFT JOIN `%s`.`data_types` AS sdt ON sdt.id = sp.data_type_id
            LEFT JOIN `%s`.`uoms` AS su ON su.id = sp.uom_id
            LEFT JOIN `%s`.`dimensions` AS sd ON sd.id = sp.dimension_id
            WHERE sp.`is_deleted` = 0
            ON DUPLICATE KEY UPDATE
                `id` = VALUES(`id`),
                `variable_name` = VALUES(`variable_name`),
                `display_name` = VALUES(`display_name`),
                `short_description` = VALUES(`short_description`),
                `data_type` = VALUES(`data_type`),
                `unit_name` = VALUES(`unit_name`),
                `unit_symbol` = VALUES(`unit_symbol`),
                `dimension_name` = VALUES(`dimension_name`);
            """, target, source, source, source, source);

        String deleteParameters = String.format("""
            DELETE tp
            FROM `%s`.`parameters` AS tp
            LEFT JOIN `%s`.`parameters` AS sp
                ON sp.`id` = tp.`id` AND sp.`is_deleted` = 0
            WHERE sp.`id` IS NULL;
            """, target, source);

        String insertExpressions = String.format("""
            INSERT INTO `%s`.`expressions`
            SELECT
                se.`id`,
                se.`variable_name`,
                se.`display_name`,
                se.`short_description`,
                se.`expression`,
                su.name AS unit_name,
                su.symbol AS unit_symbol
            FROM `%s`.`expressions` AS se
            LEFT JOIN `%s`.`uoms` AS su ON su.id = se.uom_id
            WHERE se.`is_deleted` = 0
            ON DUPLICATE KEY UPDATE
                `id` = VALUES(`id`),
                `variable_name` = VALUES(`variable_name`),
                `display_name` = VALUES(`display_name`),
                `short_description` = VALUES(`short_description`),
                `expression` = VALUES(`expression`),
                `unit_name` = VALUES(`unit_name`),
                `unit_symbol` = VALUES(`unit_symbol`);
            """, target, source, source);

        String deleteExpressions = String.format("""
            DELETE te
            FROM `%s`.`expressions` AS te
            LEFT JOIN `%s`.`expressions` AS se
                ON se.`id` = te.`id` AND se.`is_deleted` = 0
            WHERE se.`id` IS NULL;
            """, target, source);

        String insertParameterResults = String.format("""
            INSERT INTO `%s`.`parameter_results`
            SELECT
                srp.`id`,
                srp.`report_id`,
                srp.`parameter_id`,
                srp.`string_value`,
                srp.`date_value`,
                srp.`number_value`,
                srp.`boolean_value`
            FROM `%s`.`report_parameters` AS srp
            LEFT JOIN `%s`.`parameters` AS sp ON sp.id = srp.parameter_id
            WHERE srp.`is_deleted` = 0 AND srp.`verified` = 1
            ON DUPLICATE KEY UPDATE
                `id` = VALUES(`id`),
                `report_id` = VALUES(`report_id`),
                `parameter_id` = VALUES(`parameter_id`),
                `string_value` = VALUES(`string_value`),
                `date_value` = VALUES(`date_value`),
                `number_value` = VALUES(`number_value`),
                `boolean_value` = VALUES(`boolean_value`);
            """, target, source, source);

        String deleteParameterResults = String.format("""
            DELETE tpr
            FROM `%s`.`parameter_results` AS tpr
            LEFT JOIN `%s`.`report_parameters` AS srp
                ON srp.`id` = tpr.`id`
                AND srp.`is_deleted` = 0
                AND srp.`verified` = 1
            WHERE srp.`id` IS NULL;
            """, target, source);

        String insertExpressionResults = String.format("""
            INSERT INTO `%s`.`expression_results`
            SELECT
                se.`id`,
                se.`report_id`,
                se.`expression_id`,
                se.`data_type_id`,
                se.`string_value`,
                se.`date_value`,
                se.`number_value`,
                se.`boolean_value`
            FROM `%s`.`evaluations` AS se
            WHERE se.`is_deleted` = 0 AND se.`verified` = 1
            ON DUPLICATE KEY UPDATE
                `id` = VALUES(`id`),
                `report_id` = VALUES(`report_id`),
                `expression_id` = VALUES(`expression_id`),
                `data_type_id` = VALUES(`data_type_id`),
                `string_value` = VALUES(`string_value`),
                `date_value` = VALUES(`date_value`),
                `number_value` = VALUES(`number_value`),
                `boolean_value` = VALUES(`boolean_value`);
            """, target, source);

        String deleteExpressionResults = String.format("""
            DELETE ter
            FROM `%s`.`expression_results` AS ter
            LEFT JOIN `%s`.`evaluations` AS se
                ON se.`id` = ter.`id`
                AND se.`is_deleted` = 0
                AND se.`verified` = 1
            WHERE se.`id` IS NULL;
            """, target, source);

        queries.add(insertReports);
        queries.add(deleteReports);
        queries.add(insertParameters);
        queries.add(deleteParameters);
        queries.add(insertExpressions);
        queries.add(deleteExpressions);
        queries.add(insertParameterResults);
        queries.add(deleteParameterResults);
        queries.add(insertExpressionResults);
        queries.add(deleteExpressionResults);

        return queries;
    }
}
