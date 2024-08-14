import { Parameter, Expression } from "../../../../models";
import { ColDef } from 'ag-grid-community';

const DATA_TYPE_DATE: number = 1;
const DATA_TYPE_STRING: number = 2;
const DATA_TYPE_NUMBER: number = 3;
const DATA_TYPE_BOOLEAN: number = 4;

export function buildParameterColumns(parameters: Parameter[]): ColDef[] {
  return parameters?.map((parameter) => {
    return {
      ...getMetaData(parameter)
    } as ColDef;
  }) ?? [];
}

export function buildExpressionColumns(expressions: Expression[]): ColDef[] {
  return expressions?.map((expression) => {
    return {
      headerName: expression.displayName,
      field: `evaluations.${expression.variableName}.value`,
      cellDataType: 'number',
      editable: true,
      valueParser: (params) => isNaN(Number(params.newValue)) ? Number(params.newValue) : '',
      tooltipValueGetter: (params) => params.data.notes || params.data.expression || '',
      cellStyle: params => {
        if(params.data.notes && (params.data.value === null || params.data.value === undefined)){
          return {'border-color': 'red'};
        }
        return {'border-color': ''};
      }
    } as ColDef;
  }) ?? [];
}

function getMetaData(parameter: Parameter): ColDef {
  if(parameter.dataTypeId === DATA_TYPE_DATE){
    return {headerName: parameter.displayName, field: `reportParameters.${parameter.variableName}.dateValue`, cellDataType: 'dateString'} as ColDef;
  }
  else if(parameter.dataTypeId === DATA_TYPE_STRING){
    return {headerName: parameter.displayName, field: `reportParameters.${parameter.variableName}.stringValue`, cellDataType: 'text'} as ColDef;
  }
  else if(parameter.dataTypeId === DATA_TYPE_NUMBER){
    return {headerName: parameter.displayName, field: `reportParameters.${parameter.variableName}.numberValue`, cellDataType: 'number'} as ColDef;
  }
  else if(parameter.dataTypeId === DATA_TYPE_BOOLEAN){
    return {headerName: parameter.displayName, field: `reportParameters.${parameter.variableName}.booleanValue`, cellDataType: 'boolean'} as ColDef;
  }
  return {};
}