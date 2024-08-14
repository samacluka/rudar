import { CellClassParams, ValueSetterParams, IRowNode } from 'ag-grid-community';

export function areVarsAvailable(params: CellClassParams, map: Map<number, string[]>): boolean {
    const index: number = params.node.rowIndex;
    const availableVars: string[] = map?.get(index) || [];
    const expression: string = params.data.expression;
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
    if(!larger?.length || !smaller?.length) return false;
    return smaller.every(e => larger.includes(e));
}

export function variableNameValueSetter(params: ValueSetterParams, that: any): boolean {
    let newValue = params.newValue;
    if(!isValidVariableName(newValue)) {
      this.toastr.error('Variable names must only contain letters, numbers, and underscores');
      newValue = removeAndCamelCase(newValue);
    }
    params.data.variableName = newValue;
    updateVariableNameList(that);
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

export function hasDuplicates(duplicates: string[], variableNames: string[]): boolean {
    if(!duplicates?.length || !variableNames?.length) return false;
    return duplicates.some(e => variableNames.includes(e));
}

export function variableNameCellStyles(params: CellClassParams, duplicates: string[]): {[key: string]: string} {
    if (duplicates.includes(params.data.variableName)) {
        return {'border-color': 'red'};
    }
    return {'border-color': ''};
}

export function updateVariableNameList(that: any){
    that.variableNames = [];
    that.gridApi.forEachNode((rowNode: IRowNode) => that.variableNames.push(rowNode.data.variableName));
    that.variableNamesChange.emit(that.variableNames);
  }