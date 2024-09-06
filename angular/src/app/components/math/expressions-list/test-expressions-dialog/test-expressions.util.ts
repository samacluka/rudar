import { GridOptions, GetRowIdParams, GridReadyEvent, ValueFormatterParams, ColDef, ValueGetterParams, ITooltipParams } from 'ag-grid-community';

export function getGridOptions(that: any, gridApi: string): GridOptions {
    
    let expressionColDef: ColDef = getExpressionColDef(gridApi);
    let valueColDef: ColDef = getValueColDef(gridApi);
    
    let columnDefs: ColDef[] = [];
    columnDefs.push({ headerName: 'Variable Name', field: 'variableName' });
    if(Object.keys(expressionColDef).length !== 0) columnDefs.push(expressionColDef);
    columnDefs.push(valueColDef);

    return {
        columnDefs: [
            ...columnDefs,
            {
                headerName: 'UOM',
                field: 'uomId',
                valueFormatter: (params: ValueFormatterParams) => {
                    return that.uomMap?.get(params.value) ?? '';
                }
            }
        ],
        defaultColDef: { flex: 1 },
        getRowId: (params: GetRowIdParams): string => `${params.data.id}`,
        onGridReady: (params: GridReadyEvent) => { that[gridApi] = params.api },
        suppressRowClickSelection: true,
        singleClickEdit: true,
        tooltipShowDelay: 0,
        tooltipHideDelay: 1500,
        tooltipMouseTrack: true
    } as GridOptions;
}

function getExpressionColDef(gridApi: string): ColDef {
    if(gridApi === 'expressionsApi'){
        return {
            colId: 'expressions',
            headerName: 'Expression',
            field: 'expression',
            flex: 2,
            tooltipValueGetter: (params: ITooltipParams) => {
                return params.data.expression ?? null;
            }
        } as ColDef;
    }
    else {
        return {};
    }
}

function getValueColDef(gridApi: string): ColDef {
    if(gridApi === 'expressionsApi'){
        return {
            colId: 'values',
            headerName: 'Value',
            field: 'value',
            valueGetter: (params: ValueGetterParams) => {
                return params.data.evaluation?.value ?? params.data.evaluation?.errorNotes ?? '';
            },
            tooltipValueGetter: (params: ITooltipParams) => {
                return params.data.evaluation?.value ?? params.data.evaluation?.errorNotes ?? '';
            }
        } as ColDef;
    }
    else {
        return {
            colId: 'values',
            headerName: 'Value',
            field: 'value',
            editable: true,
            cellEditor: 'agNumberCellEditor'
        } as ColDef;
    }
}