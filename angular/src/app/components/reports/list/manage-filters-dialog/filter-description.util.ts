import { FilterModel } from 'ag-grid-community';
import { AgSortModel } from '../../../../models';

const reportColumns: Map<string, string> = new Map([
    ['name', 'Name'],
    ['notes', 'Notes'],
    ['hasBlocks', 'Has Blocks'],
    ['hasEmbeddings', 'Has Embeddings']
]);

export function isValidFilter(filterModel: FilterModel, sortModels: AgSortModel[], parameters: Map<number, string>, expressions: Map<number, string>): boolean {
    let isValid: boolean = false;

    if(filterModel){
        isValid = Object.keys(filterModel)?.some(key => getColumnName(key, parameters, expressions) !== undefined) ?? false;
    }

    if(!isValid && sortModels && sortModels.length){
        isValid = sortModels.some(sortModel => getColumnName(sortModel.colId, parameters, expressions) !== undefined);
    }

    return isValid;
}

export function generateDescription(filterModel: FilterModel, sortModels: AgSortModel[], parameters: Map<number, string>, expressions: Map<number, string>): string {
    let filterDescription = "";
    if(filterModel){
        const filterDescriptions = Object.keys(filterModel)?.map(column => {
            const columnName: string = getColumnName(column, parameters, expressions);
            if(columnName === undefined) return null;
            const filter = filterModel[column];
            return describeFilter(columnName, filter);
        }).filter(column => column !== null) ?? [];
        filterDescription = filterDescriptions.join(' AND ');
    }

    let sortDescription = "";
    if(sortModels && sortModels.length){
        sortDescription = describeSort(sortModels, parameters, expressions);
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
        return reportColumns.get(split[0]);
    }
    else if(split.length == 3) {
        if(split[0] === 'reportParameters'){
            return parameters?.get(parseInt(split[1])) ?? undefined;
        }
        else if(split[0] === 'evaluations'){
            return expressions?.get(parseInt(split[1])) ?? undefined;
        }
    }
    return undefined;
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
        if(columnName === undefined) continue;
        order.push(describeSingleSortModel(sortModel, columnName))
    }
    
    return order.join(" then ");
}

function describeSingleSortModel(sortModel: AgSortModel, columnName: string){
    const direction = sortModel.sort === 'asc' ? 'ascending' : 'descending';
    return `${columnName} ${direction}`;
}