import { CellClassParams, ValueSetterParams, IRowNode } from 'ag-grid-community';

export function areVarsAvailable(expression: string, availableVars: string[]): boolean {
    if(expression?.trim().length === 0) return true;
    const usedVars: string[] = getVariables(expression);
    return isSubset(availableVars, usedVars);
}

function getVariables(expression: string): string[] {
    const regex = /\$([a-zA-Z0-9_]+)/g;
    let match: RegExpExecArray | null;
    const results: string[] = [];

    while ((match = regex.exec(expression)) !== null) {
        results.push(match[1]);
    }

    return results;
}

function isSubset<T>(larger: T[], smaller: T[]): boolean {
    if(larger === undefined || larger === null || smaller === undefined || smaller === null) return false;
    return smaller.every(e => larger.includes(e));
}

export function variableNameValueSetter(params: ValueSetterParams, that: any): boolean {
    let newValue = params.newValue;
    if(!isValidVariableName(newValue)) {
      that.toastr.error('Variable names must only contain letters, numbers, and underscores');
      newValue = removeAndCamelCase(newValue);
    }
    params.data.variableName = newValue;
    that.syncListData();
    return newValue !== params.oldValue;
}

function isValidVariableName(str: string) {
    const regex = /^[a-zA-Z0-9_]+$/;
    return regex.test(str);
}

function removeAndCamelCase(str) {
    return str
        .replace(/[^a-zA-Z0-9\s]/g, '')
        .trim()
        .split(/\s+/)
        .map((word, index) => {
            if (index === 0) {
                return word.toLowerCase();
            }
            return word.charAt(0).toUpperCase() + word.slice(1).toLowerCase();
        })
        .join('');
}

export function variableNameCellStyles(params: CellClassParams, duplicates: string[]): {[key: string]: string} {
    if (duplicates.includes(params.data.variableName)) {
        return {'border-color': 'red'};
    }
    return {'border-color': ''};
}

export function duplicityCheck(duplicates: string[], that: any){
    let variableNames: string[] = [];
    that.duplicates = duplicates;
    that.gridApi?.forEachNode((rowNode: IRowNode) => variableNames.push(rowNode.data.variableName));
    that.hasDuplicates = hasDuplicates(duplicates, variableNames);
    that.cdr.detectChanges();
    setTimeout(() => that.gridApi?.refreshCells({ force: true, columns: ['variableName'] }), 0);
}

function hasDuplicates(duplicates: string[], variableNames: string[]): boolean {
    if(!duplicates?.length || !variableNames?.length) return false;
    return duplicates.some(e => variableNames.includes(e));
}