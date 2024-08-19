import { FilterModel } from 'ag-grid-community';
import { AgSortModel } from '../../../../models';

export function generateDescription(filterModel: FilterModel, sortModel: AgSortModel[], parameters: Map<number, string>, expressions: Map<number, string>): string {
    let filterDescription = "";
    if(filterModel){
        const filterDescriptions = Object.keys(filterModel)?.map(column => {
            const columnName: string = getColumnName(column, parameters, expressions);
            const filter = filterModel[column];
            return describeFilter(columnName, filter);
        }) ?? [];
        filterDescription = filterDescriptions.join(' AND ');
    }

    let sortDescription = "";
    if(sortModel && sortModel.length){
        sortDescription = describeSort(sortModel, parameters, expressions);
    }

    if(filterDescription.length && sortDescription){
        return `${filterDescription} ORDERING BY ${sortDescription}`;
    }
    else if(filterDescription.length){
        return filterDescription;
    }
    else if(sortDescription){
        return `ORDERING BY ${sortDescription}`;
    }
    
    return '';
}

function getColumnName(column: string, parameters: Map<number, string>, expressions: Map<number, string>): string {
    let split: string[] = column.split(".");
    if(split.length == 1) {
        return split[0];
    }
    else if(split.length == 3) {
        if(split[0] === 'reportParameters'){
            return parameters?.get(parseInt(split[1])) ?? column;
        }
        else if(split[0] === 'evaluations'){
            return expressions?.get(parseInt(split[1])) ?? column;
        }
    }
    return column;
}

function describeFilter(column: string, filter: any): string {
    if (filter.conditions && filter.conditions.length > 0) {
    return describeComplexFilter(column, filter);
    } else {
    const filterValue = describeFilterValue(filter);
    return `${column} ${filterValue}`;
    }
}

function describeComplexFilter(column: string, filter: any): string {
    const conditionDescriptions = filter.conditions!.map(condition => describeFilterValue(condition));
    const operator = filter.operator || "AND";
    const joinedConditions = conditionDescriptions.join(` ${operator} `);
    return `(${joinedConditions}) on ${column}`;
}

function describeFilterValue(filter: any): string {
    switch (filter.type) {
    case 'equals':
        return `is equal to "${filter.filter}"`;
    case 'notEqual':
        return `is not equal to "${filter.filter}"`;
    case 'lessThan':
        return `is less than "${filter.filter}"`;
    case 'lessThanOrEqual':
        return `is less than or equal to "${filter.filter}"`;
    case 'greaterThan':
        return `is greater than "${filter.filter}"`;
    case 'greaterThanOrEqual':
        return `is greater than or equal to "${filter.filter}"`;
    case 'inRange':
        return `is between "${filter.filter}" and "${filter.filterTo}"`;
    case 'contains':
        return `contains "${filter.filter}"`;
    case 'notContains':
        return `does not contain "${filter.filter}"`;
    case 'startsWith':
        return `starts with "${filter.filter}"`;
    case 'endsWith':
        return `ends with "${filter.filter}"`;
    case 'blank':
        return `is blank`;
    case 'notBlank':
        return `is not blank`;
    default:
        return '';
    }
}

function describeSort(sortModels: AgSortModel[], parameters: Map<number, string>, expressions: Map<number, string>): string {
    let columnName: string;
    
    let order = [];
    for(let sortModel of sortModels){
        columnName = getColumnName(sortModel.colId, parameters, expressions);
        order.push(describeSingleSortModel(sortModel, columnName))
    }
    
    return order.join(" then ");
}

function describeSingleSortModel(sortModel: AgSortModel, columnName: string){
    const direction = sortModel.sort === 'asc' ? 'ascending' : 'descending';
    return `${columnName} ${direction}`;
}