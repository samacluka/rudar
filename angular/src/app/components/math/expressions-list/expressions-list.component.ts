import { CommonModule } from '@angular/common';
import { AfterViewInit, ChangeDetectorRef, Component, EventEmitter, Input, OnChanges, OnInit, Output, SimpleChanges } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatGridListModule } from '@angular/material/grid-list';
import { AgGridAngular } from 'ag-grid-angular';
import { Constant, Expression, MathData, Parameter, UOM } from '../../../models';
import { GridOptions, GridApi, GetRowIdParams, IRowNode, GridReadyEvent, ValueFormatterParams, ValueSetterParams, RowDragEndEvent, CellClassParams } from 'ag-grid-community';
import { MatDialog, MatDialogRef } from '@angular/material/dialog';
import { Observable, Subscription } from 'rxjs';
import { HttpService } from '../../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { AgSelectComponent } from '../../partials/ag-select/ag-select.component';
import { ConfirmationDialogComponent } from '../../dialogs/confirmation-dialog/confirmation-dialog.component';
import { areVarsAvailable, variableNameValueSetter, hasDuplicates, variableNameCellStyles, updateVariableNameList } from '../math.util';

@Component({
  selector: 'app-expressions-list',
  standalone: true,
  imports: [CommonModule, AgGridAngular, MatGridListModule, MatButtonModule],
  templateUrl: './expressions-list.component.html',
  styleUrl: './expressions-list.component.scss'
})
export class ExpressionsListComponent implements OnInit, OnChanges {

  @Input() expressions: Expression[];
  @Input() parameters: Parameter[];
  @Input() constants: Constant[];
  @Input() uoms: UOM[];
  @Input() uomMap: Map<number, string>;
  
  
  hasDuplicates: boolean;
  duplicates: string[];
  @Input() duplicate$: Observable<string[]>;

  variableNames: string [] = [];
  @Output() variableNamesChange = new EventEmitter<string[]>();
  variablesMap: Map<number, string[]>;

  gridApi: GridApi;
  anySelected: boolean;

  private dialogRef: MatDialogRef<any> = null;
  private duplicatesSubscription: Subscription;
  private httpSaveSubscription: Subscription;
  private httpDeleteSubscription: Subscription;

  constructor(private httpService: HttpService, private dialog: MatDialog, private toastr: ToastrService, private cdr: ChangeDetectorRef) {}

  ngOnInit(): void {
    this.duplicatesSubscription = this.duplicate$.subscribe(duplicates => {
      this.duplicates = duplicates;
      this.hasDuplicates = hasDuplicates(duplicates, this.variableNames);
      this.cdr.detectChanges();
      this.gridApi?.refreshCells({ force: true, columns: ['variableNames'] });
    });
  }

  ngOnChanges(changes: SimpleChanges): void {
    if (changes['constants'] || changes['parameters'] || changes['expressions']) {
      this.buildVariablesMap();
    }
  }

  buildVariablesMap(){
    let prevVars: string[] = [];
    let expressions: Expression[] = [];
    let newMap = new Map<number, string[]>();

    prevVars.push(...(this.constants?.map(c => c.variableName) ?? []));
    prevVars.push(...(this.parameters?.map(p => p.variableName) ?? []));

    if(this.gridApi) this.gridApi.forEachNode((node, i) => expressions.push({...node.data, orderNumber: i+1} as Expression));
    else expressions = [...(this.expressions ?? [])];

    expressions?.forEach((node: Expression, index: number) => {
      newMap.set(index, prevVars);
      prevVars = [...prevVars, node.variableName];
    });

    this.variablesMap = newMap;
  }

  getGridOptions(): GridOptions {
    return {
      columnDefs: [
        {
          headerName: 'ID',
          field: 'id',
          headerCheckboxSelection: true,
          checkboxSelection: true,
          rowDrag: true,
          filter: 'agNumberColumnFilter'
        },
        {
          colId: 'variableNames',
          headerName: 'Variable Name',
          field: 'variableName',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agTextCellEditor',
          valueSetter: params => variableNameValueSetter(params, this),
          cellStyle: params => variableNameCellStyles(params, this.duplicates)
        },
        {
          headerName: 'Display Name',
          field: 'displayName',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agTextCellEditor'
        },
        {
          colId: 'expressions',
          headerName: 'Expression',
          field: 'expression',
          editable: true,
          cellEditor: 'agLargeTextCellEditor',
          cellEditorPopup: true,
          flex: 3,
          cellStyle: params => {
            if(this.variablesMap?.size <= 0){
              this.buildVariablesMap();
            }
            if (!areVarsAvailable(params, this.variablesMap)) {
                return {'border-color': 'red'};
            }
            return {'border-color': ''};
          },
          valueSetter: (params: ValueSetterParams) => {
            if(params.newValue !== params.oldValue){
              params.data.expression = params.newValue;
              this.buildVariablesMap();
              return true;
            }
            return false;
          }
        },
        {
          headerName: 'UOM',
          field: 'uomId',
          editable: true,
          cellEditor: AgSelectComponent,
          cellEditorParams: {
            getOptions: () => this.uoms,
            that: this,
            multiple: false,
            keyField: 'id',
            dispField: 'abbreviation'
          },
          valueFormatter: (params: ValueFormatterParams) => {
            return this.uomMap?.get(params.value) ?? '';
          }
        }
      ],
      defaultColDef: { flex: 1 },
      getRowId: (params: GetRowIdParams): string => `${params.data.id}`,
      onGridReady: (params: GridReadyEvent) => { 
        this.gridApi = params.api;
        updateVariableNameList(this);
      },
      onSelectionChanged: (_) => this.anySelected = this.gridApi.getSelectedRows()?.length !== 0,
      rowDragManaged: true,
      rowDragMultiRow: true,
      rowSelection: "multiple",
      suppressRowClickSelection: true,
      singleClickEdit: true,
      onRowDragEnd: (params: RowDragEndEvent) => {
        this.buildVariablesMap();
        params.api.refreshCells({ force: true, columns: ['expressions'] });
      }
    } as GridOptions;
  }

  addNewRow(){
    let index = this.gridApi.getDisplayedRowCount();

    let newRow = {
      variableName: '',
      displayName: '',
      expression: '',
      uomId: null
    } as Expression;

    let applyTransactionParams = { 
      add: [newRow],
      addIndex: index
    };
    
    this.gridApi.applyTransaction(applyTransactionParams);

    this.buildVariablesMap();
  }

  saveAll() {
    let all: Expression[] = [];
    this.gridApi.forEachNode((node, i) => all.push({...node.data, orderNumber: i+1} as Expression));
    this.httpSaveSubscription = this.httpService.saveMathData({expressions: all} as MathData).subscribe((mathData: MathData) => {
      let newRows: Expression[] = mathData?.expressions ?? [];
      if(newRows.length){
        this.toastr.success(`Successfully saved expressions`, 'Success');
        this.gridApi.applyTransaction({remove: all});
        this.gridApi.applyTransaction({add: newRows});
      }
      else {
        this.toastr.error(`There was a problem while saving the expressions`, 'Error');
      }
    });
  }

  openDeleteConfirmationDialog(){
    if(!this.anySelected) return;

    const selected: Expression[] = this.gridApi.getSelectedNodes().map((node: IRowNode) => node.data as Expression);
    let html: string = selected.reduce((acc: string, c: Expression) => {
      return acc +
        `<li>` +
        (c.id ? `${c.id}` : '') +
        (c.id && c.displayName ? ` | ` : '') +
        `</li>`;
    }, "");

    const theseItems = `these parameters`;
    const thisItem = `this parameter`;
    const message = `Are you sure you would like to delete ${selected.length > 1 ? theseItems : thisItem}?`;

    this.dialogRef = this.dialog.open(ConfirmationDialogComponent, {
      height: "60%",
      width: "40%",
      data: {
        title: `Delete?`,
        allowCloseWithoutAction: true,
        message: `${message} <ul>${html}</ul>`,
        confirm: {
          text: `Confirm`,
          callback: () => {
            this.deleteSelected(selected);
            this.gridApi.deselectAll();
            this.dialogRef.close();
          },
          that: this,
          args: []
        },
        cancel: {
          text: `Cancel`,
          callback: () => {
            this.dialogRef.close();
          },
          that: this,
          args: []
        }
      }
    });
  }

  private deleteSelected(toRemove: Expression[]){
    this.httpDeleteSubscription = this.httpService.deleteMathData({expressions: toRemove} as MathData).subscribe(() => {
      this.toastr.success(`${toRemove.length} Expressions deleted`, 'Success');
      const selectedIds = new Set<number>(toRemove.map(c => c.id));
      this.expressions = this.expressions.filter(c => !selectedIds.has(c.id));
      updateVariableNameList(this);
    });
  }

  ngOnDestroy(): void {
    if(this.duplicatesSubscription) this.duplicatesSubscription.unsubscribe();
    if(this.httpSaveSubscription) this.httpSaveSubscription.unsubscribe();
    if(this.httpDeleteSubscription) this.httpDeleteSubscription.unsubscribe();
  }

}
