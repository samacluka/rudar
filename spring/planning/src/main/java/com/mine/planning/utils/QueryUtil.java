package com.mine.planning.utils;

import com.mine.planning.models.entities.ReportStatus;
import com.mine.planning.models.filters.AgFilterModel;
import com.mine.planning.models.filters.QueryConditions;
import com.mine.planning.models.filters.AgSortModel;
import lombok.AccessLevel;
import lombok.NoArgsConstructor;

import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.regex.Pattern;

@NoArgsConstructor(access = AccessLevel.PRIVATE)
public class QueryUtil {

    private final static String SPACE = " ";

    private final static String OP_DELIMITER = ".";
    private final static String OP_PARAM_START = ":";
    private final static String OP_AND = " AND ";
    private final static String OP_OR = " OR ";
    private final static String OP_IS_NULL = " IS NULL ";
    private final static String OP_IS_NOT_NULL = " IS NOT NULL ";
    private final static String OP_LIKE = " LIKE ";
    private final static String OP_NOT_LIKE = " NOT LIKE ";
    private final static String OP_BETWEEN = " BETWEEN ";
    private final static String OP_EQUAL = " = ";
    private final static String OP_NOT_EQUAL = " != ";
    private final static String OP_GREATER_THAN = " > ";
    private final static String OP_GREATER_THAN_OR_EQUAL = " >= ";
    private final static String OP_LESS_THAN = " < ";
    private final static String OP_LESS_THAN_OR_EQUAL = " <= ";
    private final static String OP_FUZZY = "%";

    private final static String DATA_TYPE_STRING = "text";
    private final static String DATA_TYPE_DATE = "date";
    private final static String DATA_TYPE_NUMBER = "number";
    private final static String DATA_TYPE_BOOLEAN = "boolean";

    private final static String FILTER_TYPE_BLANK = "blank";
    private final static String FILTER_TYPE_NOT_BLANK = "notBlank";
    private final static String FILTER_TYPE_NONE = "none";
    private final static String FILTER_TYPE_IN_RANGE = "inRange";
    private final static String FILTER_TYPE_EQUAL = "equals";
    private final static String FILTER_TYPE_NOT_EQUAL = "notEqual";
    private final static String FILTER_TYPE_LESS_THAN = "lessThan";
    private final static String FILTER_TYPE_LESS_THAN_OR_EQUAL = "lessThanOrEqual";
    private final static String FILTER_TYPE_GREATER_THAN = "greaterThan";
    private final static String FILTER_TYPE_GREATER_THAN_OR_EQUAL = "greaterThanOrEqual";
    private final static String FILTER_TYPE_CONTAINS = "contains";
    private final static String FILTER_TYPE_NOT_CONTAINS = "notContains";
    private final static String FILTER_TYPE_STARTS_WITH = "startsWith";
    private final static String FILTER_TYPE_ENDS_WITH = "endsWith";

    private final static String CUSTOM_FILTER_TYPE_UNPROCESSED = "unprocessed";
    private final static String CUSTOM_FILTER_TYPE_PROCESSING = "processing";
    private final static String CUSTOM_FILTER_TYPE_PROCESSED = "processed";
    private final static String CUSTOM_FILTER_TYPE_FAILURE = "failure";

    private static Map<String, String> tableAliases;
    private static Map<String, String> columnNames;
    private static Map<String, String> fkNames;
    private static Map<String, Object> customFilterParameters;

    static {
        initializeTableAliases();
        initializeColumnNames();
        initializeFkNames();
        initializeCustomFilterParameters();
    }

    private static void initializeTableAliases() {
        tableAliases = Map.of(
                "reports", "r",
                "evaluations", "e",
                "reportParameters", "rp",
                "reportStatus", "rs"
        );
    }

    private static void initializeColumnNames() {
        columnNames = Map.of(
                "value", "value",
                "stringValue", "string_value",
                "dateValue", "date_value",
                "numberValue", "number_value",
                "booleanValue", "boolean_value",
                "id", "id",
                "reportStatusId", "report_status_id",
                "isIgnored", "is_ignored"
        );
    }

    private static void initializeFkNames() {
        fkNames = Map.of(
                "e", "expression_id",
                "rp", "parameter_id"
        );
    }

    private static void initializeCustomFilterParameters() {
        customFilterParameters = Map.of(
                "unprocessed", ReportStatus.values.UNPROCESSED.getValue(),
                "processing", ReportStatus.values.PROCESSING.getValue(),
                "processed", ReportStatus.values.PROCESSED.getValue(),
                "failure", ReportStatus.values.FAILED.getValue()
        );
    }

    public static QueryConditions generateQueryConditions(Map<String, AgFilterModel> agFilterModels, List<AgSortModel> agSortModels, String defaultWhere, String defaultOrderBy, String startWhere) {
        String orderBy = generateOrderBy(agSortModels, defaultOrderBy);
        if (agFilterModels == null || agFilterModels.isEmpty()) {
            return new QueryConditions(defaultWhere, new HashMap<>(), orderBy);
        }

        StringBuilder whereClause = new StringBuilder();
        Map<String, Object> queryParams = new HashMap<>();
        boolean first = true;
        int fkNum = 0;
        int paramNum = 0;

        for (Map.Entry<String, AgFilterModel> entry : agFilterModels.entrySet()) {
            AgFilterModel filter = entry.getValue();

            if (!first) whereClause.append(") AND (");

            if(filter.getConditions() == null || filter.getConditions().isEmpty()) {
                handleSingleFilter(whereClause, queryParams, entry.getKey(), filter, first, paramNum++, fkNum++);
            } else {
                whereClause.append("(");
                for(int i  = 0; i < filter.getConditions().size(); i++){
                    if(i != 0) whereClause.append(") ").append(filter.getOperator()).append(" (");
                    handleSingleFilter(whereClause, queryParams, entry.getKey(), filter.getConditions().get(i), first, paramNum++, fkNum++);
                }
                whereClause.append(")");
            }

            first = false;
        }

        String where = !whereClause.toString().isBlank() ? "(" + whereClause + ")" : defaultWhere;
        where = (startWhere != null && !startWhere.isBlank() ? startWhere : "") + where;
        return new QueryConditions(where, queryParams, orderBy);
    }

    private static String generateOrderBy(List<AgSortModel> agSortModels, String defaultOrderBy){
        if(agSortModels == null || agSortModels.isEmpty()) return defaultOrderBy;

        List<String> order = agSortModels.stream().map(QueryUtil::handleSingleSortModel).toList();
        String orderBy = String.join(", ", order);

        return orderBy.isBlank() ? defaultOrderBy : orderBy;
    }

    private static String handleSingleSortModel(AgSortModel agSortModel){
        if(agSortModel == null || agSortModel.getColId() == null || agSortModel.getColId().isBlank()) return null;

        String tableAlias = getTableAlias(agSortModel.getColId());
        String columnName = getColumnName(agSortModel.getColId());
        String direction = agSortModel.getSort() == null || agSortModel.getSort().isBlank() ? "" : agSortModel.getSort();
        return String.format("%s%s%s %s", tableAlias, OP_DELIMITER, columnName, direction);
    }

    private static void handleSingleFilter(StringBuilder whereClause, Map<String, Object> queryParams, String keys, AgFilterModel filter, boolean first, int paramNum, int fkNum){
        if(filter.getConditions() != null && !filter.getConditions().isEmpty()) return;
        if(FILTER_TYPE_NONE.equals(filter.getType())) return;

        String tableAlias = getTableAlias(keys);
        String columnName = getColumnName(keys);
        Integer fkId = getFKID(keys);
        String parameterName = generateParameterName(columnName, paramNum);

        appendFKCondition(whereClause, queryParams, filter, fkId, tableAlias, fkNum);
        appendFilterCondition(whereClause, queryParams, filter, tableAlias, columnName, parameterName);
    }

    private static String generateParameterName(String columnName, int paramNum) {
        return columnName.replaceAll("[^a-zA-Z0-9]", "") + "_param" + paramNum;
    }

    private static void appendFKCondition(StringBuilder whereClause, Map<String, Object> queryParams, AgFilterModel filter, Integer fkId, String tableAlias, int fkNum) {
        if(FILTER_TYPE_BLANK.equals(filter.getType())) {
            // handle the case of the whole row missing
            whereClause.append(tableAlias)
                    .append(OP_DELIMITER)
                    .append("id")
                    .append(OP_IS_NULL)
                    .append(OP_OR);
        }
        if (fkId != null) {
            String fkName = "fkid" + fkNum;
            whereClause.append(tableAlias)
                    .append(OP_DELIMITER)
                    .append(fkNames.get(tableAlias))
                    .append(OP_NOT_EQUAL)
                    .append(OP_PARAM_START)
                    .append(fkName)
                    .append(OP_OR)
                    .append(tableAlias)
                    .append(OP_DELIMITER)
                    .append(fkNames.get(tableAlias))
                    .append(OP_EQUAL)
                    .append(OP_PARAM_START)
                    .append(fkName)
                    .append(OP_AND);
            queryParams.put(fkName, fkId);
        }
    }

    private static void appendFilterCondition(StringBuilder whereClause, Map<String, Object> queryParams, AgFilterModel filter, String tableAlias, String columnName, String parameterName) {
        switch (filter.getFilterType()) {
            case DATA_TYPE_NUMBER -> appendNumberOrBooleanFilterCondition(whereClause, queryParams, filter, tableAlias, columnName, parameterName);
            case DATA_TYPE_STRING -> appendTextFilterCondition(whereClause, queryParams, filter, tableAlias, columnName, parameterName);
            case DATA_TYPE_DATE -> appendDateFilterCondition(whereClause, queryParams, filter, tableAlias, columnName, parameterName);
            default -> throw new IllegalArgumentException("Unsupported filter type: " + filter.getFilterType());
        }
    }

    private static void appendNumberOrBooleanFilterCondition(StringBuilder whereClause, Map<String, Object> queryParams, AgFilterModel filter, String tableAlias, String columnName, String parameterName) {
        List<String> numberColumns = columnNames.values().stream().filter(k -> !k.matches("[a-z]+_value")).toList();
        if(columnName.startsWith(DATA_TYPE_BOOLEAN)){
            appendBooleanFilterCondition(whereClause, queryParams, filter, tableAlias, columnName, parameterName);
        } else if(columnName.startsWith(DATA_TYPE_NUMBER) || numberColumns.contains(columnName)) {
            appendNumberFilterCondition(whereClause, queryParams, filter, tableAlias, columnName, parameterName);
        }
        else {
            throw new IllegalStateException("If filter type is number then column name must be either boolean or number");
        }
    }

    private static void appendNumberFilterCondition(StringBuilder whereClause, Map<String, Object> queryParams, AgFilterModel filter, String tableAlias, String columnName, String parameterName) {
        if (FILTER_TYPE_BLANK.equals(filter.getType())) {
            whereClause.append(tableAlias)
                    .append(OP_DELIMITER)
                    .append(columnName)
                    .append(OP_IS_NULL);
        } else if (FILTER_TYPE_NOT_BLANK.equals(filter.getType())) {
            whereClause.append(tableAlias)
                    .append(OP_DELIMITER)
                    .append(columnName)
                    .append(OP_IS_NOT_NULL);
        } else if (FILTER_TYPE_IN_RANGE.equals(filter.getType())) {
            String parameterNameTo = parameterName + "_to";
            whereClause.append(tableAlias)
                    .append(OP_DELIMITER)
                    .append(columnName)
                    .append(OP_BETWEEN)
                    .append(OP_PARAM_START)
                    .append(parameterName)
                    .append(OP_AND)
                    .append(OP_PARAM_START)
                    .append(parameterNameTo);
            queryParams.put(parameterName, filter.getFilter());
            queryParams.put(parameterNameTo, filter.getFilterTo());
        } else if (CUSTOM_FILTER_TYPE_UNPROCESSED.equals(filter.getType())
            || CUSTOM_FILTER_TYPE_PROCESSING.equals(filter.getType())
            || CUSTOM_FILTER_TYPE_PROCESSED.equals(filter.getType())
            || CUSTOM_FILTER_TYPE_FAILURE.equals(filter.getType())) {
            whereClause.append(tableAlias)
                    .append(OP_DELIMITER)
                    .append(columnName)
                    .append(OP_EQUAL)
                    .append(OP_PARAM_START)
                    .append(parameterName);
            queryParams.put(parameterName, customFilterParameters.get(filter.getType()));
        } else {
            whereClause.append(tableAlias)
                    .append(OP_DELIMITER)
                    .append(columnName)
                    .append(SPACE)
                    .append(getNumericOperator(filter.getType()))
                    .append(SPACE)
                    .append(OP_PARAM_START)
                    .append(parameterName);
            queryParams.put(parameterName, filter.getFilter());
        }
    }

    private static void appendTextFilterCondition(StringBuilder whereClause, Map<String, Object> queryParams, AgFilterModel filter, String tableAlias, String columnName, String parameterName) {
        whereClause.append(tableAlias)
                .append(OP_DELIMITER)
                .append(columnName)
                .append(SPACE)
                .append(getTextOperator(filter.getType(), parameterName));
        if (!FILTER_TYPE_BLANK.equals(filter.getType()) && !FILTER_TYPE_NOT_BLANK.equals(filter.getType())) {
            queryParams.put(parameterName, getTextQueryValue(filter.getType(), filter.getFilter().toString()));
        }
    }

    private static void appendDateFilterCondition(StringBuilder whereClause, Map<String, Object> queryParams, AgFilterModel filter, String tableAlias, String columnName, String parameterName) {
        if (FILTER_TYPE_BLANK.equals(filter.getType())) {
            whereClause.append(tableAlias)
                    .append(OP_DELIMITER)
                    .append(columnName)
                    .append(OP_IS_NULL);
        } else if (FILTER_TYPE_NOT_BLANK.equals(filter.getType())) {
            whereClause.append(tableAlias)
                    .append(OP_DELIMITER)
                    .append(columnName)
                    .append(OP_IS_NOT_NULL);
        } else if (filter.getDateTo() != null) {
            String parameterNameTo = parameterName + "_to";
            whereClause.append(tableAlias)
                    .append(OP_DELIMITER)
                    .append(columnName)
                    .append(OP_BETWEEN)
                    .append(OP_PARAM_START)
                    .append(parameterName)
                    .append(OP_AND)
                    .append(OP_PARAM_START)
                    .append(parameterNameTo);
            queryParams.put(parameterName, filter.getDateFrom());
            queryParams.put(parameterNameTo, filter.getDateTo());
        } else {
            whereClause.append(tableAlias)
                    .append(OP_DELIMITER)
                    .append(columnName)
                    .append(SPACE)
                    .append(getDateOperator(filter.getType()))
                    .append(SPACE)
                    .append(OP_PARAM_START)
                    .append(parameterName);
            queryParams.put(parameterName, filter.getDateFrom());
        }
    }

    private static void appendBooleanFilterCondition(StringBuilder whereClause, Map<String, Object> queryParams, AgFilterModel filter, String tableAlias, String columnName, String parameterName) {
        if (FILTER_TYPE_BLANK.equals(filter.getType())) {
            whereClause.append(tableAlias)
                    .append(OP_DELIMITER)
                    .append(columnName)
                    .append(OP_IS_NULL);
        } else if (FILTER_TYPE_NOT_BLANK.equals(filter.getType())) {
            whereClause.append(tableAlias)
                    .append(OP_DELIMITER)
                    .append(columnName)
                    .append(OP_IS_NOT_NULL);
        } else if ("true".equals(filter.getType())) {
            whereClause.append(tableAlias)
                    .append(OP_DELIMITER)
                    .append(columnName)
                    .append(OP_EQUAL)
                    .append("1");
        } else if ("false".equals(filter.getType())) {
            whereClause.append(tableAlias)
                    .append(OP_DELIMITER)
                    .append(columnName)
                    .append(OP_EQUAL)
                    .append("0");
        } else if (FILTER_TYPE_NONE.equals(filter.getType())) {
            throw new IllegalStateException("Boolean None filter type must reach here");
        }
        else {
            throw new IllegalStateException("Boolean filter type must be either blank, not blank, true, false, or none");
        }
    }

    private static String getTableAlias(String key) {
        String[] split = key.split(Pattern.quote("."));
        return switch (split.length) {
            case 1 -> tableAliases.get("reports");
            case 3 -> tableAliases.get(split[0]);
            default -> throw new IllegalStateException("Unparsable Table Name");
        };
    }

    private static String getColumnName(String key) {
        String[] split = key.split(Pattern.quote("."));
        return switch (split.length) {
            case 1 -> columnNames.get(split[0]);
            case 3 -> columnNames.get(split[2]);
            default -> throw new IllegalStateException("Unparsable Column Name");
        };
    }

    private static Integer getFKID(String key) {
        String[] split = key.split(Pattern.quote("."));
        return switch (split.length) {
            case 1 -> null;
            case 3 -> Integer.parseInt(split[1]);
            default -> throw new IllegalStateException("Unparsable FK ID");
        };
    }


    private static String getNumericOperator(String type) {
        return switch (type) {
            case FILTER_TYPE_EQUAL -> OP_EQUAL;
            case FILTER_TYPE_NOT_EQUAL -> OP_NOT_EQUAL;
            case FILTER_TYPE_LESS_THAN -> OP_LESS_THAN;
            case FILTER_TYPE_LESS_THAN_OR_EQUAL -> OP_LESS_THAN_OR_EQUAL;
            case FILTER_TYPE_GREATER_THAN -> OP_GREATER_THAN;
            case FILTER_TYPE_GREATER_THAN_OR_EQUAL -> OP_GREATER_THAN_OR_EQUAL;
            default -> throw new IllegalArgumentException("Unsupported numeric filter type: " + type);
        };
    }

    private static String getTextOperator(String type, String parameterName) {
        return switch (type) {
            case FILTER_TYPE_EQUAL -> OP_EQUAL + OP_PARAM_START + parameterName;
            case FILTER_TYPE_NOT_EQUAL -> OP_NOT_EQUAL + OP_PARAM_START + parameterName;
            case FILTER_TYPE_CONTAINS, FILTER_TYPE_STARTS_WITH, FILTER_TYPE_ENDS_WITH -> OP_LIKE + OP_PARAM_START + parameterName;
            case FILTER_TYPE_NOT_CONTAINS -> OP_NOT_LIKE + OP_PARAM_START + parameterName;
            case FILTER_TYPE_BLANK -> OP_IS_NULL;
            case FILTER_TYPE_NOT_BLANK -> OP_IS_NOT_NULL;
            default -> throw new IllegalArgumentException("Unsupported text filter type: " + type);
        };
    }

    private static String getTextQueryValue(String type, String value) {
        return switch (type) {
            case FILTER_TYPE_CONTAINS, FILTER_TYPE_NOT_CONTAINS -> OP_FUZZY + value + OP_FUZZY;
            case FILTER_TYPE_STARTS_WITH -> value + OP_FUZZY;
            case FILTER_TYPE_ENDS_WITH -> OP_FUZZY + value;
            case FILTER_TYPE_EQUAL, FILTER_TYPE_NOT_EQUAL -> value;
            default -> throw new IllegalArgumentException("Unsupported text filter type: " + type);
        };
    }

    private static String getDateOperator(String type) {
        return switch (type) {
            case FILTER_TYPE_EQUAL -> OP_EQUAL;
            case FILTER_TYPE_NOT_EQUAL -> OP_NOT_EQUAL;
            case FILTER_TYPE_LESS_THAN -> OP_LESS_THAN;
            case FILTER_TYPE_LESS_THAN_OR_EQUAL -> OP_LESS_THAN_OR_EQUAL;
            case FILTER_TYPE_GREATER_THAN -> OP_GREATER_THAN;
            case FILTER_TYPE_GREATER_THAN_OR_EQUAL -> OP_GREATER_THAN_OR_EQUAL;
            default -> throw new IllegalArgumentException("Unsupported date filter type: " + type);
        };
    }
}
