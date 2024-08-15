import { Parameter, Expression } from "../../../../models";
import { ColDef } from 'ag-grid-community';

const DATA_TYPE_DATE: number = 1;
const DATA_TYPE_STRING: number = 2;
const DATA_TYPE_NUMBER: number = 3;
const DATA_TYPE_BOOLEAN: number = 4;

export function buildParameterColumns(parameters: Parameter[]): ColDef[] {
  return parameters?.map((parameter) => {
    if(parameter === null || parameter === undefined) return null;
    return {
      headerName: parameter.displayName || "Parameter",
      field: `reportParameters.${parameter.variableName}.${getDataTypeName(parameter.dataTypeId)}Value`,
      cellDataType: getCellDataType(parameter.dataTypeId),
      editable: true,
      valueGetter: (params) => params.data?.reportParameters?.[parameter.variableName]?.numberValue,
    } as ColDef;
  })?.filter(cd => cd !== null) ?? [];
}

export function buildExpressionColumns(expressions: Expression[]): ColDef[] {
  return expressions?.map((expression) => {
    if(expression === null || expression === undefined) return null;
    return {
      headerName: expression.displayName || 'Expression',
      field: `evaluations.${expression.variableName}.value`,
      cellDataType: 'number',
      editable: true,
      valueGetter: (params) => params.data?.evaluations?.[expression.variableName]?.value,
      valueParser: (params) => !isNaN(Number(params.newValue)) ? Number(params.newValue) : null,
      tooltipValueGetter: (params) => params.data.notes || params.data.expression || '',
      cellStyle: params => {
        if(params.data.notes && (params.data.value === null || params.data.value === undefined)){
          return {'border-color': 'red'};
        }
        return {'border-color': ''};
      }
    } as ColDef;
  })?.filter(cd => cd !== null) ?? [];
}

function getDataTypeName(dataTypeId: number): string {
  switch (dataTypeId) {
    case DATA_TYPE_DATE:
      return 'date';
    case DATA_TYPE_STRING:
      return 'string';
    case DATA_TYPE_NUMBER:
      return 'number';
    case DATA_TYPE_BOOLEAN:
      return 'boolean';
    default:
      return 'string';
  }
}

function getCellDataType(dataTypeId: number): string {
  switch (dataTypeId) {
    case DATA_TYPE_DATE:
      return 'dateString';
    case DATA_TYPE_STRING:
      return 'text';
    case DATA_TYPE_NUMBER:
      return 'number';
    case DATA_TYPE_BOOLEAN:
      return 'boolean';
    default:
      return 'text';
  }
}