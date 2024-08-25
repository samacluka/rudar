import { CommonModule } from '@angular/common';
import { ChangeDetectorRef, Component, EventEmitter, Input, OnInit, Output } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatGridListModule } from '@angular/material/grid-list';
import { AgGridAngular } from 'ag-grid-angular';
import { DataType, Parameter, UOM } from '../../../models';
import { GridOptions, GridApi, GetRowIdParams, IRowNode, GridReadyEvent, ValueFormatterParams, CellClassParams } from 'ag-grid-community';
import { MatDialog, MatDialogRef } from '@angular/material/dialog';
import { Observable, Subscription } from 'rxjs';
import { HttpService } from '../../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { AgSelectComponent } from '../../partials/ag-select/ag-select.component';
import { ConfirmationDialogComponent } from '../../dialogs/confirmation-dialog/confirmation-dialog.component';
import { variableNameValueSetter, variableNameCellStyles, duplicityCheck } from '../math.util';
import { AgAutocompleteComponent } from '../../partials/ag-autocomplete/ag-autocomplete.component';

@Component({
  selector: 'app-parameters-list',
  standalone: true,
  imports: [CommonModule, AgGridAngular, MatGridListModule, MatButtonModule],
  templateUrl: './parameters-list.component.html',
  styleUrl: './parameters-list.component.scss'
})
export class ParametersListComponent implements OnInit {

  @Input() uoms: UOM[];
  @Input() uomMap: Map<number, string>;
  @Input() dataTypes: DataType[];
  @Input() dataTypeMap: Map<number, string>;

  private _parameters: Parameter[] = [];
  @Input()
  get parameters(): Parameter[] {
    return this._parameters;
  }
  set parameters(parameters: Parameter[]) {
    this._parameters = parameters;
    this.parametersChange.emit(parameters);
  }
  @Output() parametersChange: EventEmitter<Parameter[]> = new EventEmitter<Parameter[]>();

  hasDuplicates: boolean;
  duplicates: string[];
  @Input() duplicate$: Observable<string[]>;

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
    let parameters: Parameter[] = [];
    this.gridApi.forEachNode((rowNode: IRowNode) => parameters.push({...rowNode.data} as Parameter));
    this.parameters = parameters;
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
          colId: 'variableNames',
          headerName: 'Variable Name',
          field: 'variableName',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agTextCellEditor',
          valueSetter: (params) => variableNameValueSetter(params, this),
          cellStyle: (params: CellClassParams) => variableNameCellStyles(params, this.duplicates)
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
          headerTooltip: 'This will be used in prompting the LLM to better describe the desired parameter.',
          field: 'shortDescription',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agTextCellEditor',
          flex: 2
        },
        {
          headerName: 'Data Type',
          field: 'dataTypeId',
          editable: true,
          cellEditor: AgSelectComponent,
          cellEditorParams: {
            getOptions: () => this.dataTypes,
            that: this,
            multiple: false,
            keyField: 'id',
            dispField: 'name'
          },
          valueFormatter: (params: ValueFormatterParams) => {
            return this.dataTypeMap?.get(params.value) ?? '';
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
      singleClickEdit: true
    } as GridOptions;
  }

  newId: number = 0;
  addNewRow(){
    let index = this.gridApi.getDisplayedRowCount();

    let newRow = {
      id: --this.newId,
      variableName: '',
      displayName: '',
      dataTypeId: null,
      uomId: null
    } as Parameter;

    let applyTransactionParams = { 
      add: [newRow],
      addIndex: index
    };
    
    this.gridApi.applyTransaction(applyTransactionParams);
  }

  saveAll() {
    let allParameters: Parameter[] = [];
    this.gridApi.forEachNode((node, i) => allParameters.push({...node.data, orderNumber: i+1} as Parameter));
    this.httpSaveSubscription = this.httpService.saveParameters(allParameters).subscribe((parameters: Parameter[]) => {
      if(parameters.length){
        this.toastr.success(`Successfully saved parameters`, 'Success');
        this.gridApi.applyTransaction({remove: allParameters});
        this.gridApi.applyTransaction({add: parameters});
      }
      else {
        this.toastr.error(`There was a problem while saving the parameters`, 'Error');
      }
    });
  }

  openDeleteConfirmationDialog(){
    if(!this.anySelected) return;

    const selected: Parameter[] = this.gridApi.getSelectedNodes().map((node: IRowNode) => node.data as Parameter);
    let html: string = selected.reduce((acc: string, p: Parameter) => {
      return acc +
        p.displayName ? `<li>` +
        (p.id && p.id > 0 ? `${p.id}` : '') +
        (p.id && p.id > 0 && p.displayName ? ` | ` : '') +
        (p.displayName ? `${p.displayName}` : '') +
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

  private deleteSelected(toRemove: Parameter[]){
    this.httpDeleteSubscription = this.httpService.deleteParameters(toRemove).subscribe(() => {
      this.toastr.success(`${toRemove.length} Parameters deleted`, 'Success');
      this.gridApi.applyTransaction({remove: toRemove});
      this.updateList();
    });
  }

  ngOnDestroy(): void {
    if(this.duplicatesSubscription) this.duplicatesSubscription.unsubscribe();
    if(this.httpSaveSubscription) this.httpSaveSubscription.unsubscribe();
    if(this.httpDeleteSubscription) this.httpDeleteSubscription.unsubscribe();
  }

}
