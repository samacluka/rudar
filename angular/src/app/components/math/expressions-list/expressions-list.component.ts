import { CommonModule } from '@angular/common';
import { ChangeDetectorRef, Component, EventEmitter, Input, OnInit, Output } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatGridListModule } from '@angular/material/grid-list';
import { AgGridAngular } from 'ag-grid-angular';
import { Constant, Expression, Parameter, UOM } from '../../../models';
import { GridOptions, ValueFormatterParams, ValueSetterParams, RowDragEndEvent, EditableCallbackParams, ValueGetterParams } from 'ag-grid-community';
import { MatDialog, MatDialogRef } from '@angular/material/dialog';
import { Observable, Subscription } from 'rxjs';
import { HttpService } from '../../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { areVarsAvailable, variableNameValueSetter, variableNameCellStyles, duplicityCheck } from '../math.util';
import { AgAutocompleteComponent } from '../../partials/ag-autocomplete/ag-autocomplete.component';
import { EditableListButtonsComponent } from '../../base/editable-list-buttons/editable-list-buttons.component';
import { BaseEditableListComponent } from '../../base/base-editable-list.component';
import { MatIconModule } from '@angular/material/icon';
import { MatTooltipModule } from '@angular/material/tooltip';

@Component({
  selector: 'app-expressions-list',
  standalone: true,
  imports: [CommonModule, AgGridAngular, MatGridListModule, MatButtonModule, MatIconModule, MatTooltipModule, EditableListButtonsComponent],
  templateUrl: './expressions-list.component.html',
  styleUrl: './expressions-list.component.scss'
})
export class ExpressionsListComponent extends BaseEditableListComponent<Expression> implements OnInit {

  override itemNamePlural: string = 'expressions';
  override itemNameSingular: string = 'expression';
  override hasOrderNumber: boolean = true;
  override hasUpdateable: boolean = true;
  override listData: Expression[] = [];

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
  @Input()
  get expressions(): Expression[] {
    return this.listData;
  }
  set expressions(expressions: Expression[]) {
    this.listData = expressions;
    this.initListDataOrderMap();
    this.expressionsChange.emit(expressions);
  }
  @Output() expressionsChange: EventEmitter<Expression[]> = new EventEmitter<Expression[]>();
  
  hasDuplicates: boolean;
  duplicates: string[];
  @Input() duplicate$: Observable<string[]>;

  hasInvalidExpressions: boolean = false;
  expressionValidityMap: Map<number, boolean>;
  duplicatesSubscription: Subscription;

  override dialogRef: MatDialogRef<any> = null;

  override httpSave = this.httpService.saveExpressions.bind(this.httpService);
  override httpDelete = this.httpService.deleteExpressions.bind(this.httpService);

  constructor(private httpService: HttpService, private cdr: ChangeDetectorRef, toastr: ToastrService, dialog: MatDialog) {
    super(toastr, dialog);
  }

  ngOnInit(): void {
    this.duplicatesSubscription = this.duplicate$.subscribe((duplicates: string[]) => {
      duplicityCheck(duplicates, this);
    });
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
          ...this.getDefaultOrderNumberColDef()
        },
        {
          headerName: 'Variable Name',
          field: 'variableName',
          filter: 'agTextColumnFilter',
          editable: (params: EditableCallbackParams) => params.data.updatable || params.data.id < 0,
          cellEditor: 'agTextCellEditor',
          valueSetter: params => variableNameValueSetter(params, this),
          cellStyle: params => variableNameCellStyles(params, this.duplicates)
        },
        {
          headerName: 'Display Name',
          field: 'displayName',
          filter: 'agTextColumnFilter',
          editable: (params: EditableCallbackParams) => params.data.updatable || params.data.id < 0,
          cellEditor: 'agTextCellEditor'
        },
        {
          headerName: 'Short Description',
          field: 'shortDescription',
          filter: 'agTextColumnFilter',
          editable: (params: EditableCallbackParams) => params.data.updatable || params.data.id < 0,
          cellEditor: 'agTextCellEditor',
          flex: 2
        },
        {
          headerName: 'Expression',
          field: 'expression',
          editable: (params: EditableCallbackParams) => params.data.updatable || params.data.id < 0,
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
          filter: 'agTextColumnFilter',
          editable: (params: EditableCallbackParams) => params.data.updatable || params.data.id < 0,
          cellEditor: AgAutocompleteComponent,
          cellEditorParams: {
            getOptions: () => this.uoms,
            that: this,
            multiple: false,
            keyField: 'id',
            dispField: 'name',
            groupField: 'dimension.name'
          },
          filterValueGetter: (params: ValueGetterParams) => {
            return this.uomMap?.get(params.data.uomId) ?? '';
          },
          valueFormatter: (params: ValueFormatterParams) => {
            return this.uomMap?.get(params.value) ?? '';
          },
          flex: 2
        }
      ],
      ...this.getDefaultGridParameters()
    } as GridOptions;
  }

  override onRowDragEndCallback(params: RowDragEndEvent): void {
    this.checkExpressionValidity();
    params.api.refreshCells({ force: true, columns: ['expression'] });
  }

  override addNewRowCallback(newRow: Expression, index: number): void {
    this.checkExpressionValidity([newRow], index);
  }

  override postInsertDuplicateRowCallback(newRow: Expression, index: number): void {
    duplicityCheck([newRow.variableName], this);
  }

  override httpDeleteCallback(): void {
    this.checkExpressionValidity();
  }

  override ngOnDestroy(): void {
    super.ngOnDestroy();
    if(this.duplicatesSubscription) this.duplicatesSubscription.unsubscribe();
    if(this.httpSaveSubscription) this.httpSaveSubscription.unsubscribe();
    if(this.httpDeleteSubscription) this.httpDeleteSubscription.unsubscribe();
  }

}
