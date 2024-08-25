import { CommonModule } from '@angular/common';
import { ChangeDetectorRef, Component, EventEmitter, Input, OnInit, Output } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatGridListModule } from '@angular/material/grid-list';
import { AgGridAngular } from 'ag-grid-angular';
import { GridOptions, GridApi, GetRowIdParams, IRowNode, GridReadyEvent, ValueFormatterParams, CellClassParams} from 'ag-grid-community';
import { Constant, UOM } from '../../../models';
import { MatDialog, MatDialogRef } from '@angular/material/dialog';
import { Observable, Subscription } from 'rxjs';
import { HttpService } from '../../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { ConfirmationDialogComponent } from '../../dialogs/confirmation-dialog/confirmation-dialog.component';
import { variableNameValueSetter, variableNameCellStyles, duplicityCheck} from '../math.util';
import { AgAutocompleteComponent } from '../../partials/ag-autocomplete/ag-autocomplete.component';

@Component({
  selector: 'app-constants-list',
  standalone: true,
  imports: [CommonModule, AgGridAngular, MatGridListModule, MatButtonModule],
  templateUrl: './constants-list.component.html',
  styleUrl: './constants-list.component.scss'
})
export class ConstantsListComponent implements OnInit {

  @Input() uoms: UOM[];
  @Input() uomMap: Map<number, string>;

  private _constants: Constant[] = [];
  @Input()
  get constants(): Constant[] {
    return this._constants;
  }
  set constants(constants: Constant[]) {
    this._constants = constants;
    this.constantsChange.emit(constants);
  }
  @Output() constantsChange: EventEmitter<Constant[]> = new EventEmitter<Constant[]>();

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
    let constants: Constant[] = [];
    this.gridApi.forEachNode((rowNode: IRowNode) => constants.push({...rowNode.data} as Constant));
    this.constants = constants;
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
          field: 'shortDescription',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agTextCellEditor',
          flex: 2
        },
        {
          headerName: 'Value',
          field: 'value',
          filter: 'agNumberColumnFilter',
          editable: true,
          cellEditor: 'agNumberCellEditor',
          type: 'rightAligned'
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
      value: null,
      uomId: null,
      orderNumber: index + 1
    } as Constant;

    let applyTransactionParams = { 
      add: [newRow],
      addIndex: index
    };
    
    this.gridApi.applyTransaction(applyTransactionParams);
  }

  saveAll() {
    let allConstants: Constant[] = [];
    this.gridApi.forEachNode((node, i) => allConstants.push({...node.data, orderNumber: i+1} as Constant));
    this.httpSaveSubscription = this.httpService.saveConstants(allConstants).subscribe((constants: Constant[]) => {
      if(constants.length){
        this.toastr.success(`Successfully saved constants`, 'Success');
        this.gridApi.applyTransaction({remove: allConstants});
        this.gridApi.applyTransaction({add: constants});
      }
      else {
        this.toastr.error(`There was a problem while saving the constants`, 'Error');
      }
    });
  }

  openDeleteConfirmationDialog(){
    if(!this.anySelected) return;

    const selected: Constant[] = this.gridApi.getSelectedNodes().map((node: IRowNode) => node.data as Constant);
    let html: string = selected.reduce((acc: string, c: Constant) => {
        return acc +
        c.displayName ? `<li>` +
        (c.id && c.id > 0 ? `${c.id}` : '') +
        (c.id && c.id > 0 && c.displayName ? ` | ` : '') +
        (c.displayName ? `${c.displayName}` : '') +
        `</li>` : '';
    }, "");

    const theseItems = `these constants`;
    const thisItem = `this constant`;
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

  private deleteSelected(toRemove: Constant[]){
    this.httpDeleteSubscription = this.httpService.deleteConstants(toRemove).subscribe(() => {
      this.toastr.success(`${toRemove.length} Constants deleted`, 'Success');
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
