package com.mine.planning.utils;

import com.mine.planning.models.entities.Filter;
import com.mine.planning.models.grouped.QueryConditions;
import com.mine.planning.models.grouped.Sort;
import lombok.AccessLevel;
import lombok.NoArgsConstructor;

import java.util.HashMap;
import java.util.Map;
import java.util.regex.Pattern;

@NoArgsConstructor(access = AccessLevel.PRIVATE)
public class QueryUtil {

    private static Map<String, String> tableAliases;
    private static Map<String, String> columnNames;
    private static Map<String, String> fkNames;

    static {
        initializeTableAliases();
        initializeColumnNames();
        initializeFkNames();
    }

    private static void initializeTableAliases() {
        tableAliases = Map.of(
                "reports", "r",
                "evaluations", "e",
                "reportParameters", "rp"
        );
    }

    private static void initializeColumnNames() {
        columnNames = Map.of(
                "value", "value",
                "stringValue", "string_value",
                "dateValue", "date_value",
                "numberValue", "number_value",
                "booleanValue", "boolean_value"
        );
    }

    private static void initializeFkNames() {
        fkNames = Map.of(
                "e", "expression_id",
                "rp", "parameter_id"
        );
    }

    public static String generateOrderBy(Sort sort, String defaultOrderBy){
        if(sort == null || sort.getColumn() == null || sort.getColumn().isBlank()) return defaultOrderBy;

        String tableAlias = getTableAlias(sort.getColumn());
        String columnName = getColumnName(sort.getColumn());
        String direction = sort.getDirection() == null || sort.getDirection().isBlank() ? "" : sort.getDirection();
        String orderBy = String.format("%s.%s %s", tableAlias, columnName, direction);

        return orderBy.isBlank() ? defaultOrderBy : orderBy;
    }

    public static QueryConditions generateQueryConditions(Map<String, Filter.AgModel> filters, boolean startWithWhere) {
        if (filters == null || filters.isEmpty()) {
            return new QueryConditions(null, new HashMap<>());
        }

        StringBuilder whereClause = new StringBuilder(startWithWhere ? "WHERE " : "");
        Map<String, Object> queryParams = new HashMap<>();
        boolean first = true;
        int fkNum = 0;
        int paramNum = 0;

        for (Map.Entry<String, Filter.AgModel> entry : filters.entrySet()) {
            Filter.AgModel filter = entry.getValue();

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

        String where = !whereClause.toString().isBlank() ? "(" + whereClause + ")" : null;
        return new QueryConditions(where, queryParams);
    }

    private static void handleSingleFilter(StringBuilder whereClause, Map<String, Object> queryParams, String keys, Filter.AgModel filter, boolean first, int paramNum, int fkNum){
        if(filter.getConditions() != null && !filter.getConditions().isEmpty()) return;
        if("none".equals(filter.getType())) return;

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

    private static void appendFKCondition(StringBuilder whereClause, Map<String, Object> queryParams, Filter.AgModel filter, Integer fkId, String tableAlias, int fkNum) {
        if("blank".equals(filter.getType())) {
            // handle the case of the whole row missing
            whereClause.append(tableAlias)
                    .append(".id IS NULL OR ");
        }
        if (fkId != null) {
            String fkName = "fkid" + fkNum;
            whereClause.append(tableAlias)
                    .append(".")
                    .append(fkNames.get(tableAlias))
                    .append(" != :")
                    .append(fkName)
                    .append(" OR ")
                    .append(tableAlias)
                    .append(".")
                    .append(fkNames.get(tableAlias))
                    .append(" = :")
                    .append(fkName)
                    .append(" AND ");
            queryParams.put(fkName, fkId);
        }
    }

    private static void appendFilterCondition(StringBuilder whereClause, Map<String, Object> queryParams, Filter.AgModel filter, String tableAlias, String columnName, String parameterName) {
        switch (filter.getFilterType()) {
            case "number" -> appendNumberOrBooleanFilterCondition(whereClause, queryParams, filter, tableAlias, columnName, parameterName);
            case "text" -> appendTextFilterCondition(whereClause, queryParams, filter, tableAlias, columnName, parameterName);
            case "date" -> appendDateFilterCondition(whereClause, queryParams, filter, tableAlias, columnName, parameterName);
            default -> throw new IllegalArgumentException("Unsupported filter type: " + filter.getFilterType());
        }
    }

    private static void appendNumberOrBooleanFilterCondition(StringBuilder whereClause, Map<String, Object> queryParams, Filter.AgModel filter, String tableAlias, String columnName, String parameterName) {
        if(columnName.startsWith("boolean")){
            appendBooleanFilterCondition(whereClause, queryParams, filter, tableAlias, columnName, parameterName);
        } else if(columnName.startsWith("number")) {
            appendNumberFilterCondition(whereClause, queryParams, filter, tableAlias, columnName, parameterName);
        }
        else {
            throw new IllegalStateException("If filter type is number then column name must be either boolean or number");
        }
    }

    private static void appendNumberFilterCondition(StringBuilder whereClause, Map<String, Object> queryParams, Filter.AgModel filter, String tableAlias, String columnName, String parameterName) {
        if ("blank".equals(filter.getType())) {
            whereClause.append(tableAlias)
                    .append(".")
                    .append(columnName)
                    .append(" IS NULL");
        } else if ("notBlank".equals(filter.getType())) {
            whereClause.append(tableAlias)
                    .append(".")
                    .append(columnName)
                    .append(" IS NOT NULL");
        } else if ("inRange".equals(filter.getType())) {
            String parameterNameTo = parameterName + "_to";
            whereClause.append(tableAlias)
                    .append(".")
                    .append(columnName)
                    .append(" BETWEEN :")
                    .append(parameterName)
                    .append(" AND :")
                    .append(parameterNameTo);
            queryParams.put(parameterName, filter.getFilter());
            queryParams.put(parameterNameTo, filter.getFilterTo());
        } else {
            whereClause.append(tableAlias)
                    .append(".")
                    .append(columnName)
                    .append(" ")
                    .append(getNumericOperator(filter.getType()))
                    .append(" :")
                    .append(parameterName);
            queryParams.put(parameterName, filter.getFilter());
        }
    }

    private static void appendTextFilterCondition(StringBuilder whereClause, Map<String, Object> queryParams, Filter.AgModel filter, String tableAlias, String columnName, String parameterName) {
        whereClause.append(tableAlias)
                .append(".")
                .append(columnName)
                .append(" ")
                .append(getTextOperator(filter.getType(), parameterName));
        if (!"blank".equals(filter.getType()) && !"notBlank".equals(filter.getType())) {
            queryParams.put(parameterName, getTextQueryValue(filter.getType(), filter.getFilter().toString()));
        }
    }

    private static void appendDateFilterCondition(StringBuilder whereClause, Map<String, Object> queryParams, Filter.AgModel filter, String tableAlias, String columnName, String parameterName) {
        if ("blank".equals(filter.getType())) {
            whereClause.append(tableAlias)
                    .append(".")
                    .append(columnName)
                    .append(" IS NULL");
        } else if ("notBlank".equals(filter.getType())) {
            whereClause.append(tableAlias)
                    .append(".")
                    .append(columnName)
                    .append(" IS NOT NULL");
        } else if (filter.getDateTo() != null) {
            String parameterNameTo = parameterName + "_to";
            whereClause.append(tableAlias)
                    .append(".")
                    .append(columnName)
                    .append(" BETWEEN :")
                    .append(parameterName)
                    .append(" AND :")
                    .append(parameterNameTo);
            queryParams.put(parameterName, filter.getDateFrom());
            queryParams.put(parameterNameTo, filter.getDateTo());
        } else {
            whereClause.append(tableAlias)
                    .append(".")
                    .append(columnName)
                    .append(" ")
                    .append(getDateOperator(filter.getType()))
                    .append(" :")
                    .append(parameterName);
            queryParams.put(parameterName, filter.getDateFrom());
        }
    }

    private static void appendBooleanFilterCondition(StringBuilder whereClause, Map<String, Object> queryParams, Filter.AgModel filter, String tableAlias, String columnName, String parameterName) {
        if ("blank".equals(filter.getType())) {
            whereClause.append(tableAlias)
                    .append(".")
                    .append(columnName)
                    .append(" IS NULL");
        } else if ("notBlank".equals(filter.getType())) {
            whereClause.append(tableAlias)
                    .append(".")
                    .append(columnName)
                    .append(" IS NOT NULL");
        } else if ("true".equals(filter.getType())) {
            whereClause.append(tableAlias)
                    .append(".")
                    .append(columnName)
                    .append(" = 1");
        } else if ("false".equals(filter.getType())) {
            whereClause.append(tableAlias)
                    .append(".")
                    .append(columnName)
                    .append(" = 0");
        } else if ("none".equals(filter.getType())) {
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
            case 1 -> split[0];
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
            case "equals" -> "=";
            case "notEqual" -> "!=";
            case "lessThan" -> "<";
            case "lessThanOrEqual" -> "<=";
            case "greaterThan" -> ">";
            case "greaterThanOrEqual" -> ">=";
            default -> throw new IllegalArgumentException("Unsupported numeric filter type: " + type);
        };
    }

    private static String getTextOperator(String type, String parameterName) {
        return switch (type) {
            case "equals" -> "= :" + parameterName;
            case "notEqual" -> "!= :" + parameterName;
            case "contains", "startsWith", "endsWith" -> "LIKE :" + parameterName;
            case "notContains" -> "NOT LIKE :" + parameterName;
            case "blank" -> "IS NULL";
            case "notBlank" -> "IS NOT NULL";
            default -> throw new IllegalArgumentException("Unsupported text filter type: " + type);
        };
    }

    private static String getTextQueryValue(String type, String value) {
        return switch (type) {
            case "contains", "notContains" -> "%" + value + "%";
            case "startsWith" -> value + "%";
            case "endsWith" -> "%" + value;
            case "equals", "notEqual" -> value;
            default -> throw new IllegalArgumentException("Unsupported text filter type: " + type);
        };
    }

    private static String getDateOperator(String type) {
        return switch (type) {
            case "equals" -> "=";
            case "notEqual" -> "!=";
            case "lessThan" -> "<";
            case "lessThanOrEqual" -> "<=";
            case "greaterThan" -> ">";
            case "greaterThanOrEqual" -> ">=";
            default -> throw new IllegalArgumentException("Unsupported date filter type: " + type);
        };
    }
}
