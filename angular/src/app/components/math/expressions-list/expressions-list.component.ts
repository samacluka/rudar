import { CommonModule } from '@angular/common';
import { ChangeDetectorRef, Component, EventEmitter, Input, OnInit, Output } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatGridListModule } from '@angular/material/grid-list';
import { AgGridAngular } from 'ag-grid-angular';
import { Expression, UOM } from '../../../models';
import { GridOptions, ValueFormatterParams, ValueSetterParams, RowDragEndEvent, ValueGetterParams, RowNode, CellValueChangedEvent } from 'ag-grid-community';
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
import { BreakpointObserver } from '@angular/cdk/layout';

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
  @Input() override listData: Expression[] = [];

  @Input() uoms: UOM[];
  @Input() uomMap: Map<number, string>;

  @Output() variableNameChange: EventEmitter<string[]> = new EventEmitter<string[]>();
  
  hasDuplicates: boolean;
  duplicates: string[];
  @Input() duplicate$: Observable<string[]>;

  availableVariableNames: string[];
  @Input() availableVariableName$: Observable<string[]>;

  hasInvalidExpressions: boolean = false;
  expressionValidityMap: Map<number, boolean>;
  expressionValidityMapIsBuilt: boolean;

  duplicatesSubscription: Subscription;
  availableVariableNamesSubscription: Subscription;

  override dialogRef: MatDialogRef<any> = null;

  override httpSave = this.httpService.saveExpressions.bind(this.httpService);
  override httpDelete = this.httpService.deleteExpressions.bind(this.httpService);

  // DO NOT REMOVE: cdr here is necessary for math.util.ts
  constructor(private httpService: HttpService, private cdr: ChangeDetectorRef, toastr: ToastrService, dialog: MatDialog, breakpointObserver: BreakpointObserver) {
    super(toastr, dialog, breakpointObserver);
  }

  ngOnInit(): void {
    this.duplicatesSubscription = this.duplicate$.subscribe((duplicates: string[]) => {
      duplicityCheck(duplicates, this);
    });

    this.availableVariableNamesSubscription = this.availableVariableName$.subscribe((availableVariableNames: string[]) => {
      this.availableVariableNames = availableVariableNames;
      this.checkExpressionValidity();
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
        isValid = areVarsAvailable(node.expression, availVars);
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
          headerName: 'UOM',
          field: 'uomId',
          filter: 'agTextColumnFilter',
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

  private emitVariableNames(): void {
    let variableNames: string[] = [];
    this.gridApi.forEachNode((node, i) => variableNames.push(node.data.variableName));
    this.variableNameChange.emit(variableNames);
  }

  override onRowDragEndCallback(params: RowDragEndEvent): void {
    this.checkExpressionValidity();
    params.api.refreshCells({ force: true, columns: ['expression'] });
  }

  override preInsertDuplicateRowCallback(newRow: Expression, index: number): Expression {
    newRow.variableName = null;
    return newRow;
  }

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
    if(this.httpSaveSubscription) this.httpSaveSubscription.unsubscribe();
    if(this.httpDeleteSubscription) this.httpDeleteSubscription.unsubscribe();
    if(this.duplicatesSubscription) this.duplicatesSubscription.unsubscribe();
    if(this.availableVariableNamesSubscription) this.availableVariableNamesSubscription.unsubscribe();
  }

}
