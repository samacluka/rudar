import { Parameter, Expression, DATA_TYPE } from "../../../../models";
import { ColDef, INumberFilterParams, IFilterOptionDef, ValueSetterParams, ValueGetterParams, ValueParserParams, ValueFormatterParams } from 'ag-grid-community';

export function buildParameterColumns(parameters: Parameter[]): ColDef[] {
  return parameters?.map((parameter) => {
    if(parameter === null || parameter === undefined) return null;
    return {
      headerName: parameter.displayName || "Parameter",
      field: `reportParameters.${parameter.id}.${getDataTypeName(parameter.dataTypeId)}Value`,
      cellDataType: getCellDataType(parameter.dataTypeId),
      ...getDataTypeSpecificProperties(parameter.dataTypeId),
      editable: true,
      valueSetter: anyValueSetter
    } as ColDef;
  })?.filter(cd => cd !== null) ?? [];
}

export function buildExpressionColumns(expressions: Expression[]): ColDef[] {
  return expressions?.map((expression) => {
    if(expression === null || expression === undefined) return null;
    return {
      headerName: expression.displayName || 'Expression',
      field: `evaluations.${expression.id}.value`,
      cellDataType: 'number',
      filter: 'agNumberColumnFilter',
      valueParser: numberValueParser,
      tooltipValueGetter: (params) => params.data.notes || params.data.expression || '',
      cellStyle: params => {
        if(params.data.notes && (params.data.value === null || params.data.value === undefined)){
          return {'border-color': 'red'};
        }
        return {'border-color': ''};
      },
      type: 'rightAligned'
    } as ColDef;
  })?.filter(cd => cd !== null) ?? [];
}

function getDataTypeName(dataTypeId: number): string {
  switch (dataTypeId) {
    case DATA_TYPE.DATE:
      return 'date';
    case DATA_TYPE.STRING:
      return 'string';
    case DATA_TYPE.NUMBER:
      return 'number';
    case DATA_TYPE.BOOLEAN:
      return 'boolean';
    default:
      return 'string';
  }
}

function getCellDataType(dataTypeId: number): string {
  switch (dataTypeId) {
    case DATA_TYPE.DATE:
      return 'dateString';
    case DATA_TYPE.STRING:
      return 'text';
    case DATA_TYPE.NUMBER:
      return 'number';
    case DATA_TYPE.BOOLEAN:
      return 'boolean';
    default:
      return 'text';
  }
}

function getDataTypeSpecificProperties(dataTypeId: number): any {
  switch (dataTypeId) {
    case DATA_TYPE.DATE:
      return {
        filter: 'agDateColumnFilter'
      };
    case DATA_TYPE.STRING:
      return {
        filter: 'agTextColumnFilter'
      };
    case DATA_TYPE.NUMBER:
      return { 
        filter: 'agNumberColumnFilter', 
        type: 'rightAligned'
      };
    case DATA_TYPE.BOOLEAN:
      return { 
        filter: 'agNumberColumnFilter', 
        filterParams: booleanFilter
      };
    default:
      return {};
  }
}

function anyValueSetter(params: ValueSetterParams){
  let val = getNestedProperty(params.data, params.colDef.field);
  if(params.data.dataTypeId === DATA_TYPE.STRING){
    params.newValue = val;
  } else if(params.data.dataTypeId === DATA_TYPE.DATE){
    params.newValue = val;
  } else if(params.data.dataTypeId === DATA_TYPE.NUMBER){
    val = !isNaN(Number(val)) ? Number(val) : params.oldValue;
  } else if(params.data.dataTypeId === DATA_TYPE.BOOLEAN){
    params.newValue = val;
  }
  return params.newValue !== params.oldValue;
}

function getNestedProperty(obj, path){
  if (!obj || typeof path !== 'string') {
    return undefined;
  }
  return path.split('.').reduce((acc, prop) => acc && acc[prop], obj);
}

const numberValueParser = (params: ValueParserParams) => !isNaN(Number(params.newValue)) ? Number(params.newValue) : null;

const booleanFilter: INumberFilterParams = {
  filterOptions: [
      {
        displayKey: 'none',
        displayName: '<None>',
        predicate: (_, cellValue) => true,
        numberOfInputs: 0,
      },
      {
        displayKey: 'blank',
        displayName: 'Blank',
        predicate: (_, cellValue) => cellValue === null || cellValue === undefined,
        numberOfInputs: 0,
      },
      {
        displayKey: 'notBlank',
        displayName: 'Not Blank',
        predicate: (_, cellValue) => cellValue !== null && cellValue !== undefined,
        numberOfInputs: 0,
      },
      {
          displayKey: 'true',
          displayName: 'True',
          predicate: (_, cellValue) => +cellValue === 1,
          numberOfInputs: 0,
      },
      {
          displayKey: 'false',
          displayName: 'False',
          predicate: (_, cellValue) => +cellValue === 0,
          numberOfInputs: 0,
      }
  ] as IFilterOptionDef[]
};