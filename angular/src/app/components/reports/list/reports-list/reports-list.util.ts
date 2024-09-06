import { Parameter, Expression, DATA_TYPE, REPORT_STATUS, ReportParameter } from "../../../../models";
import { ColDef, INumberFilterParams, IFilterOptionDef, ValueSetterParams, ValueParserParams, ValueFormatterParams } from 'ag-grid-community';
import { StaticService } from "../../../../services/static.service";

export function buildParameterColumns(parameters: Parameter[]): ColDef[] {
  return parameters?.filter(p => p !== null && p !== undefined)?.map((parameter) => {
    return {
      headerName: parameter.displayName || "Parameter",
      headerTooltip: parameter.shortDescription,
      field: `reportParameters.${parameter.id}.${getDataTypeName(parameter.dataTypeId)}Value`,
      cellDataType: getCellDataType(parameter.dataTypeId),
      ...getDataTypeSpecificProperties(parameter.dataTypeId),
      editable: true,
      valueSetter: reportParamsValueSetter,
      tooltipValueGetter: (params) => {
        if(reportParameterInError(params, parameter)){
          return params.data.reportParameters[parameter.id].notes;
        }
        return '';
      },
      cellStyle: (params) => {
        if(reportParameterInError(params, parameter)){
          return {'border-color': 'red'};
        }
        return {'border-color': ''};
      }
    } as ColDef;
  })?.filter(cd => cd !== null) ?? [];
}

export function buildExpressionColumns(expressions: Expression[]): ColDef[] {
  return expressions?.filter(e => e !== null && e !== undefined)?.map((expression) => {
    return {
      headerName: expression.displayName || 'Expression',
      headerTooltip: expression.shortDescription,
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
      valueFormatter: numberValueFormatter,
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
        type: 'rightAligned',
        valueFormatter: numberValueFormatter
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

function reportParameterInError(params: any, parameter: Parameter): boolean {
  return params.data.reportParameters 
    && !!params.data.reportParameters[parameter.id]?.notes
    && reportParameterIsFalsey(params.data.reportParameters[parameter.id]);
}

function reportParameterIsFalsey(reportParameter: ReportParameter): boolean {
  if(reportParameter.dataTypeId === DATA_TYPE.STRING){
    return reportParameter.stringValue === null || reportParameter.stringValue === undefined;
  } else if(reportParameter.dataTypeId === DATA_TYPE.DATE){
    return reportParameter.dateValue === null || reportParameter.dateValue === undefined;
  } else if(reportParameter.dataTypeId === DATA_TYPE.NUMBER){
    return reportParameter.numberValue === null || reportParameter.numberValue === undefined;
  } else if(reportParameter.dataTypeId === DATA_TYPE.BOOLEAN){
    return reportParameter.booleanValue === null || reportParameter.booleanValue === undefined;
  }
  return false;
}

function reportParamsValueSetter(params: ValueSetterParams){
  const levels = params.colDef.field.split(".");
  if(levels.length === 3) levels.splice(2, 1); // remove the last index
  const reportParamKey = levels.join(".");
  let reportParameters = StaticService.getNestedProperty(params.data, reportParamKey);
  if(!reportParameters) return false;

  if(reportParameters.dataTypeId === DATA_TYPE.STRING){
    StaticService.setNestedProperty(params.data, params.colDef.field, params.newValue);
  } else if(reportParameters.dataTypeId === DATA_TYPE.DATE){
    StaticService.setNestedProperty(params.data, params.colDef.field, params.newValue);
  } else if(reportParameters.dataTypeId === DATA_TYPE.NUMBER){
    if(!isNaN(Number(params.newValue))) {
      StaticService.setNestedProperty(params.data, params.colDef.field, Number(params.newValue));
    }
  } else if(reportParameters.dataTypeId === DATA_TYPE.BOOLEAN){
    StaticService.setNestedProperty(params.data, params.colDef.field, params.newValue);
  }
  
  return params.newValue !== params.oldValue;
}

const numberValueParser = (params: ValueParserParams) => !isNaN(Number(params.newValue)) ? Number(params.newValue) : null;

const numberValueFormatter = (params: ValueFormatterParams) => {
  if(isNaN(Number(params.value))) return '';
  return new Intl.NumberFormat('en-US', {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  }).format(params.value);
}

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