import { ColDef, ICellRendererParams, SelectionChangedEvent, ValueGetterParams, ValueFormatterParams, IRowNode, CellValueChangedEvent, GridOptions, GetRowIdParams, GridReadyEvent, GridApi } from 'ag-grid-community';
import { ActionsCellComponent } from './actions-cell.component';
import { BudgetLinesTableComponent } from './budget-lines-table.component';

export class AgConfig {

    private that: BudgetLinesTableComponent;
    private gridApi: GridApi;

    constructor(that: BudgetLinesTableComponent){
        this.that = that;
    }

    public updateLineTotals = (id: number): void => {
        this.that.setLineTotal(id, this.calcNodeLineTotal(this.gridApi.getRowNode(`${id}`)));
        this.that.bubbleLineTotalsUpward(id);

        let ancestorNodes: IRowNode[] = this.that.getAncenstorIds(id)
                                                .map(aid => this.gridApi.getRowNode(`${aid}`))
                                                .filter(rowNode => !!rowNode) ?? [];
        if(ancestorNodes.length){
            this.gridApi.refreshCells({
                force: true,
                suppressFlash: false,
                rowNodes: ancestorNodes,
                columns: ['rate', 'quantity', 'lineTotal']
            });
        }
    }

    public getGridOptions = (): GridOptions => {
        return {
            columnDefs: this.getColDefs(),
            defaultColDef: this.getDefaultColDef(),
            getRowStyle: this.getRowStyle,
            onSelectionChanged: this.onSelectionChange,
            getRowId: this.getRowId,
            onGridReady: this.onGridReady,
            singleClickEdit: true,
            stopEditingWhenCellsLoseFocus: true,
            rowDragManaged: true,
            rowDragMultiRow: true,
            rowSelection: "multiple",
            suppressRowClickSelection: true
        } as GridOptions;
    }

    private calcNodeLineTotal = (node: IRowNode): number => {
        if(node === null || node === undefined) return 0;
        return node.data.rate * node.data.quantity
    }

    private onGridReady = (params: GridReadyEvent) => {
        this.that.gridApi = params.api;
        this.gridApi = params.api;
    }

    private getRowId = (params: GetRowIdParams): string => {
        return params.data.id;
    }

    private getRowStyle = (params) => {
        let numAncestors = this.that.getAncenstorIds(params.node.data.id)?.length ?? 0;
        if(numAncestors == 0){
            return { "background-color": "#79AC78" };
        }
        else if(numAncestors == 1){
            return { "background-color": "#9dc99d" };
        }
        else if(numAncestors == 2){
            return { "background-color": "#D0E7D2" };
        }
        else {
            return undefined;
        }
    }

    private onSelectionChange = (event: SelectionChangedEvent): void => {
        if(event.source.indexOf('api') > -1) return;

        const selectedBudgetLines = this.gridApi.getSelectedRows();

        if (selectedBudgetLines.length > 0) {
            let descendentIds: Set<number> = new Set();

            selectedBudgetLines.forEach(budgetLine => {
                descendentIds.add(budgetLine.id);
                this.that.getDescendantIds(budgetLine.id).forEach(descendentIds.add, descendentIds);
            });

            this.gridApi.forEachNode((node) => {
                node.setSelected(descendentIds.has(node.data.id));
            });
        }
    }

    private getDefaultColDef = (): ColDef => {
        return {
            flex: 1
        };
    }

    private getColDefs = (): ColDef[] => {
        let rateOrQuantityChange = (params: CellValueChangedEvent) => this.updateLineTotals(params.data.id);
        let formatMonetaryValue = (params: ValueFormatterParams): string => Number(params.value).toFixed(2);

        return [
            { 
                headerName: "ID",
                flex: 2, 
                headerCheckboxSelection: true,
                checkboxSelection: true,
                rowDrag: true,
                cellRenderer: (params: ICellRendererParams) => {
                    let parentNums: number[] = this.that.getAncenstorIds(params.node.data.id);
                    let parentStrs = parentNums.map(n => `${n}`);
                    parentStrs.push(`<strong>${params.node.data.id}</strong>`);
                    return parentStrs.join(' | ');
                }
            },
            { 
                field: "title", 
                editable: true, 
                cellEditor: 'agTextCellEditor',
                flex: 2
            },
            { 
                field: "rate", 
                type: 'rightAligned', 
                cellEditor: 'agNumberCellEditor',
                editable: (params) => {
                    return !this.that.hasDescendants(params.node.data.id);
                },
                valueGetter: (params: ValueGetterParams) => {
                    return !this.that.hasDescendants(params.node.data.id) ? params.data.rate : null;
                },
                valueFormatter: formatMonetaryValue,
                onCellValueChanged: rateOrQuantityChange
            },
            { 
                field: "quantity", 
                type: 'rightAligned', 
                cellEditor: 'agNumberCellEditor', 
                editable: (params) => {
                    return !this.that.hasDescendants(params.node.data.id);
                },
                valueGetter: (params: ValueGetterParams) => {
                    return !this.that.hasDescendants(params.node.data.id) ? params.data.quantity : null;
                },
                valueFormatter: formatMonetaryValue,
                onCellValueChanged: rateOrQuantityChange
            },
            { 
                field: "lineTotal", 
                type: 'rightAligned',
                valueGetter: (params: ValueGetterParams) => {
                    let hasDescendants: boolean = this.that.hasDescendants(params.data.id);

                    if(!hasDescendants) {
                        return this.calcNodeLineTotal(params.node);
                    }
                    
                    return this.that.getLineTotal(params.data.id);
                },
                valueFormatter: formatMonetaryValue
            },
            {
                field: "notes",
                flex: 2,
                editable: true,
                cellEditor: 'agLargeTextCellEditor',
                cellEditorPopup: true
            },
            { 
                cellRenderer: ActionsCellComponent,
                cellRendererParams: { "that": this.that },
                type: 'rightAligned',
                flex: 2
            }
        ] as ColDef[];
    }
}