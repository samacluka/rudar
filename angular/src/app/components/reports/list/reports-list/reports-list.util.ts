import { Parameter, Expression, DATA_TYPE, REPORT_STATUS } from "../../../../models";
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
      valueSetter: reportParamsValueSetter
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

function reportParamsValueSetter(params: ValueSetterParams){
  const levels = params.colDef.field.split(".");
  if(levels.length === 3) levels.splice(2, 1); // remove the last index
  const reportParamKey = levels.join(".");
  let reportParameters = getNestedProperty(params.data, reportParamKey);
  if(!reportParameters) return false;

  if(reportParameters.dataTypeId === DATA_TYPE.STRING){
    setNestedProperty(params.data, params.colDef.field, params.newValue);
  } else if(reportParameters.dataTypeId === DATA_TYPE.DATE){
    setNestedProperty(params.data, params.colDef.field, params.newValue);
  } else if(reportParameters.dataTypeId === DATA_TYPE.NUMBER){
    if(!isNaN(Number(params.newValue))) {
      setNestedProperty(params.data, params.colDef.field, Number(params.newValue));
    }
  } else if(reportParameters.dataTypeId === DATA_TYPE.BOOLEAN){
    setNestedProperty(params.data, params.colDef.field, params.newValue);
  }
  
  return params.newValue !== params.oldValue;
}

function getNestedProperty(obj: any, path: string){
  if (!obj || typeof path !== 'string') {
    return undefined;
  }
  return path.split('.').reduce((acc, prop) => acc && acc[prop], obj);
}

function setNestedProperty(obj: any, path: string, value: any): boolean {
  if (!obj || typeof path !== 'string') {
    return false;
  }

  const properties = path.split('.');
  let current = obj;

  for (let i = 0; i < properties.length; i++) {
    const prop = properties[i];

    // If we're at the last property, set the value
    if (i === properties.length - 1) {
      current[prop] = value;
      return true;
    }

    // If the property doesn't exist, create it as an object
    if (!current[prop] || typeof current[prop] !== 'object') {
      current[prop] = {};
    }

    // Move to the next property in the path
    current = current[prop];
  }

  return false;
}

const numberValueParser = (params: ValueParserParams) => !isNaN(Number(params.newValue)) ? Number(params.newValue) : null;

export const booleanFilter: INumberFilterParams = {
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
}

export const statusFilter: INumberFilterParams = {
  maxNumConditions: 1,
  filterOptions: [
      {
        displayKey: 'none',
        displayName: '<None>',
        predicate: (_, cellValue) => true,
        numberOfInputs: 0,
      },
      {
          displayKey: 'unprocessed',
          displayName: 'Unprocessed',
          predicate: (_, cellValue) => +cellValue === REPORT_STATUS.UNPROCESSED,
          numberOfInputs: 0
      },
      {
        displayKey: 'processing',
        displayName: 'Processing',
        predicate: (_, cellValue) => +cellValue === REPORT_STATUS.PROCESSING,
        numberOfInputs: 0
      },
      {
        displayKey: 'processed',
        displayName: 'Processed',
        predicate: (_, cellValue) => +cellValue === REPORT_STATUS.PROCESSED,
        numberOfInputs: 0
      },
      {
        displayKey: 'failure',
        displayName: 'Failure',
        predicate: (_, cellValue) => +cellValue === REPORT_STATUS.FAILURE,
        numberOfInputs: 0
      }
  ] as IFilterOptionDef[]
}