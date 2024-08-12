import { CommonModule } from '@angular/common';
import { Component, Input } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatGridListModule } from '@angular/material/grid-list';
import { AgGridAngular } from 'ag-grid-angular';
import { Expression, MathData, UOM } from '../../../models';
import { GridOptions, GridApi, GetRowIdParams, IRowNode, GridReadyEvent, ValueFormatterParams } from 'ag-grid-community';
import { MatDialog, MatDialogRef } from '@angular/material/dialog';
import { Subscription } from 'rxjs';
import { HttpService } from '../../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { AgSelectComponent } from '../../partials/ag-select/ag-select.component';
import { ConfirmationDialogComponent } from '../../dialogs/confirmation-dialog/confirmation-dialog.component';
import { variableNameValueSetter } from '../math.util';

@Component({
  selector: 'app-expressions-list',
  standalone: true,
  imports: [CommonModule, AgGridAngular, MatGridListModule, MatButtonModule],
  templateUrl: './expressions-list.component.html',
  styleUrl: './expressions-list.component.scss'
})
export class ExpressionsListComponent {

  @Input() expressions: Expression[];
  @Input() uoms: UOM[];
  @Input() uomMap: Map<number, string>;
  @Input() parameters: Expression[];

  gridApi: GridApi;
  anySelected: boolean;

  private dialogRef: MatDialogRef<any> = null;
  private httpSaveSubscription: Subscription;
  private httpDeleteSubscription: Subscription;

  constructor(private httpService: HttpService, private dialog: MatDialog, private toastr: ToastrService) {}

  ngOnInit(): void {}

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
          headerName: 'Variable Name',
          field: 'variableName',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agTextCellEditor',
          valueSetter: variableNameValueSetter
        },
        {
          headerName: 'Display Name',
          field: 'displayName',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agTextCellEditor'
        },
        {
          headerName: 'Expression',
          field: 'expression',
          editable: true,
          cellEditor: 'agLargeTextCellEditor',
          cellEditorPopup: true,
          flex: 3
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
      onGridReady: (params: GridReadyEvent) => { this.gridApi = params.api },
      onSelectionChanged: (_) => this.anySelected = this.gridApi.getSelectedRows()?.length !== 0,
      rowDragManaged: true,
      rowDragMultiRow: true,
      rowSelection: "multiple",
      suppressRowClickSelection: true,
      singleClickEdit: true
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
    if(this.anySelected) return;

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
      this.parameters = this.parameters.filter(c => !selectedIds.has(c.id));
    });
  }

  ngOnDestroy(): void {
    if(this.httpSaveSubscription) this.httpSaveSubscription.unsubscribe();
    if(this.httpDeleteSubscription) this.httpDeleteSubscription.unsubscribe();
  }

}
