import { CommonModule } from '@angular/common';
import { ChangeDetectorRef, Component, EventEmitter, Input, OnInit, Output } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatGridListModule } from '@angular/material/grid-list';
import { AgGridAngular } from 'ag-grid-angular';
import { Constant, Expression, Parameter, UOM } from '../../../models';
import { GridOptions, GridApi, GetRowIdParams, IRowNode, GridReadyEvent, ValueFormatterParams, ValueSetterParams, RowDragEndEvent } from 'ag-grid-community';
import { MatDialog, MatDialogRef } from '@angular/material/dialog';
import { Observable, Subscription } from 'rxjs';
import { HttpService } from '../../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { ConfirmationDialogComponent } from '../../dialogs/confirmation-dialog/confirmation-dialog.component';
import { areVarsAvailable, variableNameValueSetter, variableNameCellStyles, duplicityCheck } from '../math.util';
import { TestExpressionsDialogComponent } from './test-expressions-dialog/test-expressions-dialog.component';
import { AgAutocompleteComponent } from '../../partials/ag-autocomplete/ag-autocomplete.component';

@Component({
  selector: 'app-expressions-list',
  standalone: true,
  imports: [CommonModule, AgGridAngular, MatGridListModule, MatButtonModule],
  templateUrl: './expressions-list.component.html',
  styleUrl: './expressions-list.component.scss'
})
export class ExpressionsListComponent implements OnInit {

  @Input() uoms: UOM[];
  @Input() uomMap: Map<number, string>;

  // CONSTANTS
  private _constants: Constant[] = [];
  @Input()
  get constants(): Constant[] {
    return this._constants;
  }
  set constants(constants: Constant[]) {
    this._constants = constants;
    this.checkExpressionValidity();
    this.gridApi?.refreshCells({ force: true, columns: ['expression']});
  }
  @Output() constantsChange: EventEmitter<Constant[]> = new EventEmitter<Constant[]>();

  // PARAMETERS
  private _parameters: Parameter[] = [];
  @Input()
  get parameters(): Parameter[] {
    return this._parameters;
  }
  set parameters(parameters: Parameter[]) {
    this._parameters = parameters;
    this.checkExpressionValidity();
    this.gridApi?.refreshCells({ force: true, columns: ['expression']});
  }
  @Output() parametersChange: EventEmitter<Parameter[]> = new EventEmitter<Parameter[]>();

  // EXPRESSIONS
  private _expressions: Expression[] = [];
  @Input()
  get expressions(): Expression[] {
    return this._expressions;
  }
  set expressions(expressions: Expression[]) {
    this._expressions = expressions;
    this.expressionsChange.emit(expressions);
  }
  @Output() expressionsChange: EventEmitter<Expression[]> = new EventEmitter<Expression[]>();
  
  hasDuplicates: boolean;
  duplicates: string[];
  @Input() duplicate$: Observable<string[]>;

  hasInvalidExpressions: boolean = false;
  expressionValidityMap: Map<number, boolean>;

  gridApi: GridApi;
  anySelected: boolean;

  private dialogRef: MatDialogRef<any> = null;
  private duplicatesSubscription: Subscription;
  private httpSaveSubscription: Subscription;
  private httpDeleteSubscription: Subscription;

  constructor(private httpService: HttpService, private dialog: MatDialog, private toastr: ToastrService, private cdr: ChangeDetectorRef) {}

  ngOnInit(): void {
    this.duplicatesSubscription = this.duplicate$.subscribe((duplicates: string[]) => {
      duplicityCheck(duplicates, this);
    });
  }

  updateList(){
    let expressions: Expression[] = [];
    this.gridApi.forEachNode((rowNode: IRowNode) => expressions.push({...rowNode.data} as Expression));
    this.expressions = expressions;
  }

  debounceCEV: any;
  checkExpressionValidity(expressions: Expression[] = [], startIndex: number = 0){
    // debouncing to avoid spamming the gridapi AND the math.component observers on init
    clearTimeout(this.debounceCEV);
    this.debounceCEV = setTimeout(() => {

      // initialize available variables names list with 
      // constants and parameters because those should always be
      // available to the expressions
      let availVars: string[] = [
        ...(this.constants?.map(c => c.variableName) ?? []),
        ...(this.parameters?.map(p => p.variableName) ?? [])
      ];
  
      // if given a starting index then copy all the old variables
      // to the new map because later we're going to override the expressionsValidityMap
      // and we dont want to lose all the variables we're not going to be looking at in this call
      let newMap: Map<number, boolean> = new Map<number, boolean>();
      if(startIndex !== 0){
        this.expressionValidityMap.forEach((value: boolean, key: number) => newMap.set(key, value));
      }
  
      // if no provided expressions list then generate from grid api or the global variable - whatever is available
      if(!expressions.length){
        if(this.gridApi) this.gridApi.forEachNode((node, i) => expressions.push({...node.data, orderNumber: i+1} as Expression));
        else expressions = [...(this.expressions ?? [])];
      }
  
      let isValid: boolean;
      this.hasInvalidExpressions = false;
      expressions?.forEach((node: Expression, index: number) => {
        isValid = areVarsAvailable(node.expression, availVars);
        if(this.hasInvalidExpressions || !isValid) this.hasInvalidExpressions = true;
        newMap.set(startIndex + index, isValid);
        availVars = [...availVars, node.variableName];
      });
  
      this.expressionValidityMap = newMap;
      this.gridApi?.refreshCells({ force: true, columns: ['expression']}); // necessary for cell styles
      this.cdr.detectChanges(); // necessary for hasInvalidExpressions
    }, 50);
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
          filter: 'agNumberColumnFilter',
          valueFormatter: (params: ValueFormatterParams) => params.data.id > 0 ? params.data.id : ''
        },
        {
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
          headerName: 'Short Description',
          field: 'shortDescription',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agTextCellEditor',
          flex: 2
        },
        {
          headerName: 'Expression',
          field: 'expression',
          editable: true,
          cellEditor: 'agLargeTextCellEditor',
          cellEditorPopup: true,
          flex: 3,
          cellStyle: params => {
            if (!this.expressionValidityMap?.get(params.node.rowIndex)) {
                return {'border-color': 'red'};
            }
            return {'border-color': ''};
          },
          valueSetter: (params: ValueSetterParams) => {
            if(params.newValue !== params.oldValue){
              params.data.expression = params.newValue;
              this.checkExpressionValidity();
              return true;
            }
            return false;
          }
        },
        {
          headerName: 'UOM',
          field: 'uomId',
          editable: true,
          cellEditor: AgAutocompleteComponent,
          cellEditorParams: {
            getOptions: () => this.uoms,
            that: this,
            multiple: false,
            keyField: 'id',
            dispField: 'name',
            groupField: 'dimension.name'
          },
          valueFormatter: (params: ValueFormatterParams) => {
            return this.uomMap?.get(params.value) ?? '';
          },
          flex: 2
        }
      ],
      defaultColDef: { flex: 1 },
      getRowId: (params: GetRowIdParams): string => `${params.data.id}`,
      onGridReady: (params: GridReadyEvent) => { this.gridApi = params.api },
      onSelectionChanged: (_) => this.anySelected = this.gridApi.getSelectedRows()?.length !== 0,
      rowDragManaged: true,
      rowDragMultiRow: true,
      rowSelection: "multiple",
      suppressRowClickSelection: true,
      singleClickEdit: true,
      onRowDragEnd: (params: RowDragEndEvent) => {
        this.checkExpressionValidity();
        params.api.refreshCells({ force: true, columns: ['expression'] });
      }
    } as GridOptions;
  }

  newId: number = 0;
  addNewRow(){
    let index = this.gridApi.getDisplayedRowCount();

    let newRow = {
      id: --this.newId,
      variableName: '',
      displayName: '',
      expression: '',
      uomId: null
    } as Expression;

    let applyTransactionParams = { 
      add: [newRow],
      addIndex: index
    };
    
    this.checkExpressionValidity([newRow], index);

    this.gridApi.applyTransaction(applyTransactionParams);
  }

  saveAll() {
    let allExpressions: Expression[] = [];
    this.gridApi.forEachNode((node, i) => allExpressions.push({...node.data, orderNumber: i+1} as Expression));
    this.httpSaveSubscription = this.httpService.saveExpressions(allExpressions).subscribe((expressions: Expression[]) => {
      if(expressions.length){
        this.toastr.success(`Successfully saved expressions`, 'Success');
        this.gridApi.applyTransaction({remove: allExpressions});
        this.gridApi.applyTransaction({add: expressions});
      }
      else {
        this.toastr.error(`There was a problem while saving the expressions`, 'Error');
      }
    });
  }

  openDeleteConfirmationDialog(){
    if(!this.anySelected) return;

    const selected: Expression[] = this.gridApi.getSelectedNodes().map((node: IRowNode) => node.data as Expression);
    let html: string = selected.reduce((acc: string, e: Expression) => {
        return acc +
          e.displayName ? `<li>` +
          (e.id && e.id > 0 ? `${e.id}` : '') +
          (e.id && e.id > 0 && e.displayName ? ` | ` : '') +
          (e.displayName ? `${e.displayName}` : '') +
          `</li>` : '';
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
    this.httpDeleteSubscription = this.httpService.deleteExpressions(toRemove).subscribe(() => {
      this.toastr.success(`${toRemove.length} Expressions deleted`, 'Success');
      this.gridApi.applyTransaction({remove: toRemove});
      this.updateList();
      this.checkExpressionValidity();
    });
  }

  openTestExpressionsDialog(){
    this.updateList();
    this.dialogRef = this.dialog.open(TestExpressionsDialogComponent, {
      height: "80%",
      width: "80%",
      data: {
        that: this,
        constants: this.constants,
        parameters: this.parameters,
        expressions: this.expressions,
        uomMap: this.uomMap
      }
    });
  }

  ngOnDestroy(): void {
    if(this.duplicatesSubscription) this.duplicatesSubscription.unsubscribe();
    if(this.httpSaveSubscription) this.httpSaveSubscription.unsubscribe();
    if(this.httpDeleteSubscription) this.httpDeleteSubscription.unsubscribe();
  }

}
