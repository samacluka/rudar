import { CommonModule } from '@angular/common';
import { Component, EventEmitter, Output } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatGridListModule } from '@angular/material/grid-list';
import { AgGridAngular } from 'ag-grid-angular';
import { UOMDimension } from '../../../models';
import { GridApi, GridOptions, GetRowIdParams, GridReadyEvent, IRowNode, ValueFormatterParams } from 'ag-grid-community';
import { MatDialog, MatDialogRef } from '@angular/material/dialog';
import { Subscription } from 'rxjs';
import { HttpService } from '../../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { ConfirmationDialogComponent } from '../../dialogs/confirmation-dialog/confirmation-dialog.component';

@Component({
  selector: 'app-dimensions-list',
  standalone: true,
  imports: [CommonModule, AgGridAngular, MatGridListModule, MatButtonModule],
  templateUrl: './dimensions-list.component.html',
  styleUrl: './dimensions-list.component.scss'
})
export class DimensionsListComponent {

  public uomDimensions: UOMDimension[];
  gridApi: GridApi;
  anySelected: boolean;

  @Output() uomDimensionsChange: EventEmitter<UOMDimension[]> = new EventEmitter<UOMDimension[]>();

  private dialogRef: MatDialogRef<any> = null;
  private httpGetUOMsSubscription: Subscription;
  private httpSaveUOMsSubscription: Subscription;
  private httpDeleteUOMsSubscription: Subscription;

  constructor(private httpService: HttpService, private dialog: MatDialog, private toastr: ToastrService) {}

  ngOnInit(): void {
    this.httpGetUOMsSubscription = this.httpService.getUOMDimensions().subscribe((uomDimensions: UOMDimension[]) => {
      this.uomDimensions = uomDimensions;
      this.uomDimensionsChange.emit(this.uomDimensions);
    });
  }

  updateList(){
    let uomDimensions: UOMDimension[] = [];
    this.gridApi.forEachNode((rowNode: IRowNode) => uomDimensions.push({...rowNode.data} as UOMDimension));
    this.uomDimensions = uomDimensions;
    this.uomDimensionsChange.emit(this.uomDimensions);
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
          headerName: 'Name',
          field: 'name',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agTextCellEditor'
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
    let newUOM = {
      id: --this.newId,
      name: '',
      pintName: ''
    } as UOMDimension;

    let applyTransactionParams = { 
      add: [newUOM],
      addIndex: this.gridApi.getDisplayedRowCount()
    };
    
    this.gridApi.applyTransaction(applyTransactionParams);
    this.updateList();
  }

  saveAll() {
    let allUOMUOMDimensions: UOMDimension[] = [];
    this.gridApi.forEachNode((node, i) => allUOMUOMDimensions.push({...node.data} as UOMDimension));
    this.httpSaveUOMsSubscription = this.httpService.saveUOMDimensions(allUOMUOMDimensions).subscribe((newUOMs: UOMDimension[]) => {
      if(newUOMs.length){
        this.toastr.success(`Successfully saved UOM Dimensions`, 'Success');
        this.gridApi.applyTransaction({remove: allUOMUOMDimensions});
        this.gridApi.applyTransaction({add: newUOMs});
      }
      else {
        this.toastr.error(`There was a problem while saving the UOM Dimensions`, 'Error');
      }
    });
  }

  openDeleteConfirmationDialog(){
    if(!this.anySelected) return;

    const selected: UOMDimension[] = this.gridApi.getSelectedNodes().map((node: IRowNode) => node.data as UOMDimension);
    let html: string = selected.reduce((acc: string, UOMDimension: UOMDimension) => {
      return acc +
          UOMDimension.name ? `<li>` +
          (UOMDimension.id && UOMDimension.id > 0 ? `${UOMDimension.id}` : '') +
          (UOMDimension.id && UOMDimension.id > 0 && UOMDimension.name ? ` | ` : '') +
          (UOMDimension.name ? `${UOMDimension.name}` : '') +
          `</li>` : '';
    }, "");

    const theseItems = `these uoms`;
    const thisItem = `this uom`;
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

  private deleteSelected(uomDimensionsToRemove: UOMDimension[]){
    this.httpDeleteUOMsSubscription = this.httpService.deleteUOMDimensions(uomDimensionsToRemove).subscribe(() => {
      this.toastr.success(`${uomDimensionsToRemove.length} Currencies deleted`, 'Success');
      const selectedIds = new Set<number>(uomDimensionsToRemove.map(c => c.id));
      this.uomDimensions = this.uomDimensions.filter(c => !selectedIds.has(c.id));
    });
  }

  ngOnDestroy(): void {
    if(this.httpGetUOMsSubscription) this.httpGetUOMsSubscription.unsubscribe();
    if(this.httpSaveUOMsSubscription) this.httpSaveUOMsSubscription.unsubscribe();
    if(this.httpDeleteUOMsSubscription) this.httpDeleteUOMsSubscription.unsubscribe();
  }

}
