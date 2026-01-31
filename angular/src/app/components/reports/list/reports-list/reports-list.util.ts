import { Parameter, Expression, DATA_TYPE, UOM } from "../../../../models";
import { ColDef, ValueFormatterParams, ValueFormatterFunc } from 'ag-grid-community';
import { BooleanFilterComponent } from "../../../partials/ag-boolean-filter.component";
import { AgBooleanBadgeComponent } from "../../../partials/ag-boolean-badge.component";

export function buildColumns(elements: (Expression | Parameter)[], uomMap: Map<number, UOM>): ColDef[] {
  if (elements == null || elements == undefined || elements.length == 0) {
    return [];
  }

  const ref: string = 'expression' in elements[0] ? 'evaluations' : 'reportParameters';

  return elements.filter(e => e !== null && e !== undefined).map((elem) => {
    return {
      headerName: elem.displayName ? `${elem.displayName}${getUOMSymbol(elem.uomId, uomMap)}` : elem.variableName,
      headerTooltip: elem.shortDescription,
      field: `${ref}.${elem.id}.${getDataTypeName(elem.dataTypeId)}Value`,
      cellDataType: getCellDataType(elem.dataTypeId),
      ...getDataTypeSpecificProperties(elem.dataTypeId),
      tooltipValueGetter: (params) => params.data?.[ref]?.[elem.id]?.errorNotes,
      cellStyle: params => {
        if(!!params.data?.[ref]?.[elem.id]?.errorNotes){
          return {'border-color': 'red'};
        }
        return {'border-color': ''};
      }
    } as ColDef;
  }).filter(cd => cd !== null);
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
        filter: BooleanFilterComponent,
        cellRenderer: AgBooleanBadgeComponent
      };
    default:
      return {};
  }
}

function getUOMSymbol(id: number, uomMap: Map<number, UOM>): string {
  if(id && uomMap && uomMap.has(id)) {
    return uomMap.get(id).symbol ? ` (${uomMap.get(id).symbol})` : '';
  }
  return '';
}

const numberValueFormatter: ValueFormatterFunc = (params: ValueFormatterParams): string => {
  const val: number = Number(params.value);
  if(Number.isNaN(val)) return '';
  return new Intl.NumberFormat('en-US', {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  }).format(val);
}