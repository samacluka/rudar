
import { ChangeDetectorRef, Component, Input, OnInit } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatGridListModule } from '@angular/material/grid-list';
import { AgGridAngular } from 'ag-grid-angular';
import { DATA_TYPE, DataType, Expression } from '../../../models';
import { GridOptions, ValueFormatterParams, ValueSetterParams, RowDragEndEvent, ValueGetterParams, RowNode, CellValueChangedEvent } from 'ag-grid-community';
import { MatDialog, MatDialogRef } from '@angular/material/dialog';
import { Observable, Subscription } from 'rxjs';
import { HttpService } from '../../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { EditableListButtonsComponent } from '../../base/editable-list-buttons/editable-list-buttons.component';
import { MatIconModule } from '@angular/material/icon';
import { MatTooltipModule } from '@angular/material/tooltip';
import { BreakpointObserver } from '@angular/cdk/layout';
import { BaseMathComponent } from '../base-math.component';
import { AutocompleteEditorComponent } from '../../partials/autocomplete-editor.component';

@Component({
    selector: 'app-expressions-list',
    imports: [AgGridAngular, MatGridListModule, MatButtonModule, MatIconModule, MatTooltipModule, EditableListButtonsComponent],
    templateUrl: './expressions-list.component.html',
    styleUrl: './expressions-list.component.scss'
})
export class ExpressionsListComponent extends BaseMathComponent<Expression> implements OnInit {

  override itemNamePlural: string = 'expressions';
  override itemNameSingular: string = 'expression';

  override nonProtectedFields: string[] = ['orderNumber', 'variableName', 'displayName', 'shortDescription', 'uomId'];

  availableVariableNames: string[];
  @Input() availableVariableName$: Observable<string[]>;

  hasInvalidExpressions: boolean = false;
  expressionValidityMap: Map<number, boolean>;
  expressionValidityMapIsBuilt: boolean;

  dataTypes: DataType[];
  dataTypeMap: Map<number, string>;
  dataTypeMapBuilt: boolean = false;

  private availableVariableNamesSubscription: Subscription;
  private httpGetDataTypesSubscription: Subscription;

  override dialogRef: MatDialogRef<any> = null;

  override httpGet = this.httpService.getExpressions.bind(this.httpService);
  override httpSave = this.httpService.saveExpressions.bind(this.httpService);
  override httpDelete = this.httpService.deleteExpressions.bind(this.httpService);

  constructor(private httpService: HttpService, cdr: ChangeDetectorRef, toastr: ToastrService, dialog: MatDialog, breakpointObserver: BreakpointObserver) {
    super(cdr, toastr, dialog, breakpointObserver);
  }

  override ngOnInit(): void {
    super.ngOnInit();

    this.availableVariableNamesSubscription = this.availableVariableName$.subscribe((availableVariableNames: string[]) => {
      this.availableVariableNames = availableVariableNames;
      this.checkExpressionValidity();
    });

    this.httpGetDataTypesSubscription = this.httpService.getDataTypes().subscribe((dataTypes: DataType[]) => {
      this.dataTypes = dataTypes ?? [];
      this.dataTypeMap = new Map( this.dataTypes.map(c => [c.id, c.name ?? '']) );
      setTimeout(() => this.dataTypeMapBuilt = true);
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
      let availVars: string[] = [...this.availableVariableNames];
  
      // if given a starting index then copy all the old variables
      // to the new map because later we're going to override the expressionsValidityMap
      // and we dont want to lose all the variables we're not going to be looking at in this call
      let newMap: Map<number, boolean> = new Map<number, boolean>();
      if(startIndex !== 0){
        this.expressionValidityMap.forEach((value: boolean, key: number) => newMap.set(key, value));
      }
  
      // if no provided expressions list then generate from grid api or the global variable - whatever is available
      if(!expressions.length){
        if(this.gridApi) this.gridApi.forEachNode((node: RowNode, i: number) => expressions.push({...node.data, orderNumber: i+1} as Expression));
        else expressions = [...(this.listData ?? [])];
      }
  
      let isValid: boolean;
      this.hasInvalidExpressions = false;
      expressions?.forEach((node: Expression, index: number) => {
        isValid = this.areVarsAvailable(node.expression, availVars);
        if(this.hasInvalidExpressions || !isValid) this.hasInvalidExpressions = true;
        newMap.set(startIndex + index, isValid);
        availVars.push(node.variableName);
      });
  
      this.expressionValidityMap = newMap;
      this.expressionValidityMapIsBuilt = true;
      this.gridApi?.refreshCells({ force: true, columns: ['expression']}); // necessary for cell styles
      this.cdr.detectChanges(); // necessary for hasInvalidExpressions
    }, 100);
  }

  getGridOptions(): GridOptions {
    return {
      columnDefs: [
        {
          ...this.getDefaultOrderNumberColDef()
        },
        {
          colId: 'variableNames',
          headerName: 'Variable Name',
          field: 'variableName',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agTextCellEditor',
          valueSetter: this.variableNameValueSetter.bind(this),
          cellStyle: this.variableNameCellStyles.bind(this)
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
          cellEditor: 'agLargeTextCellEditor',
          flex: 2,
          minWidth: 350
        },
        {
          headerName: 'Expression',
          field: 'expression',
          editable: true,
          cellEditor: 'agLargeTextCellEditor',
          cellEditorPopup: true,
          cellEditorParams: {
            maxLength: 5000
          },
          flex: 3,
          minWidth: 500,
          cellStyle: params => {
            if (this.expressionValidityMap?.has(params.node.rowIndex) && !this.expressionValidityMap?.get(params.node.rowIndex)) {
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
          headerName: 'Data Type',
          field: 'dataTypeId',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: AutocompleteEditorComponent,
          cellEditorParams: {
            getOptions: () => this.dataTypes,
            multiple: false,
            getKey: (option: any) => option.id,
            getDisp: (option: any) => option.name
          },
          filterValueGetter: (params: ValueGetterParams) => {
            switch(params.data.dataTypeId){
              case DATA_TYPE.STRING: return "String";
              case DATA_TYPE.DATE: return "Date";
              case DATA_TYPE.NUMBER: return "Number";
              case DATA_TYPE.BOOLEAN: return "Boolean";
              default: return null;
            }
          },
          valueFormatter: (params: ValueFormatterParams) => {
            return this.dataTypeMap?.get(params.value) ?? '';
          }
        },
        {
          headerName: 'Unit',
          field: 'uomId',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: AutocompleteEditorComponent,
          cellEditorParams: {
            getOptions: () => this.uoms,
            multiple: false,
            getKey: (option: any) => option.id,
            getDisp: (option: any) => option.name,
            getGroup: (option: any) => option.dimension.name
          },
          filterValueGetter: (params: ValueGetterParams) => {
            return this.uomMap?.get(params.data.uomId) ?? '';
          },
          valueFormatter: (params: ValueFormatterParams) => {
            return this.uomMap?.get(params.value) ?? '';
          }
        }
      ],
      ...this.getDefaultGridParameters()
    } as GridOptions;
  }

  override onRowDragEndCallback(params: RowDragEndEvent): void {
    this.checkExpressionValidity();
    params.api.refreshCells({ force: true, columns: ['expression'] });
  }

  override preInsertDuplicateRowCallback(newRow: Expression, index: number): Expression {
    newRow.variableName = null;
    return newRow;
  }

  override httpGetCallback = (): void => this.emitVariableNames();
  override httpDeleteCallback(): void {
    this.emitVariableNames();
    this.checkExpressionValidity();
  }

  override onCellValueChangedCallback(event: CellValueChangedEvent): void {
    if(event.colDef.field === 'variableName'){
      this.emitVariableNames();
    }
  }

  override ngOnDestroy(): void {
    super.ngOnDestroy();
    if(this.availableVariableNamesSubscription) this.availableVariableNamesSubscription.unsubscribe();
    if(this.httpGetDataTypesSubscription) this.httpGetDataTypesSubscription.unsubscribe();
  }

}
