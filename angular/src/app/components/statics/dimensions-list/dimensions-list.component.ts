import { CommonModule } from '@angular/common';
import { Component, EventEmitter, Output } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatGridListModule } from '@angular/material/grid-list';
import { AgGridAngular } from 'ag-grid-angular';
import { Dimension } from '../../../models';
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

  public dimensions: Dimension[];
  gridApi: GridApi;
  anySelected: boolean;

  @Output() dimensionsChange: EventEmitter<Dimension[]> = new EventEmitter<Dimension[]>();

  private dialogRef: MatDialogRef<any> = null;
  private httpGetUOMsSubscription: Subscription;
  private httpSaveUOMsSubscription: Subscription;
  private httpDeleteUOMsSubscription: Subscription;

  constructor(private httpService: HttpService, private dialog: MatDialog, private toastr: ToastrService) {}

  ngOnInit(): void {
    this.httpGetUOMsSubscription = this.httpService.getDimensions().subscribe((dimensions: Dimension[]) => {
      this.dimensions = dimensions;
      this.dimensionsChange.emit(this.dimensions);
    });
  }

  updateList(){
    let dimensions: Dimension[] = [];
    this.gridApi.forEachNode((rowNode: IRowNode) => dimensions.push({...rowNode.data} as Dimension));
    this.dimensions = dimensions;
    this.dimensionsChange.emit(this.dimensions);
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
      pintName: '',
      fromPint: false
    } as Dimension;

    let applyTransactionParams = { 
      add: [newUOM],
      addIndex: this.gridApi.getDisplayedRowCount()
    };
    
    this.gridApi.applyTransaction(applyTransactionParams);
    this.updateList();
  }

  saveAll() {
    let allDimensions: Dimension[] = [];
    this.gridApi.forEachNode((node, i) => allDimensions.push({...node.data} as Dimension));
    this.httpSaveUOMsSubscription = this.httpService.saveDimensions(allDimensions).subscribe((newDimensions: Dimension[]) => {
      if(newDimensions.length){
        this.toastr.success(`Successfully saved UOM Dimensions`, 'Success');
        this.gridApi.applyTransaction({remove: allDimensions});
        this.gridApi.applyTransaction({add: newDimensions});
      }
      else {
        this.toastr.error(`There was a problem while saving the UOM Dimensions`, 'Error');
      }
    });
  }

  openDeleteConfirmationDialog(){
    if(!this.anySelected) return;

    const selected: Dimension[] = this.gridApi.getSelectedNodes().map((node: IRowNode) => node.data as Dimension);
    let html: string = selected.reduce((acc: string, dimension: Dimension) => {
      return acc +
          dimension.name ? `<li>` +
          (dimension.id && dimension.id > 0 ? `${dimension.id}` : '') +
          (dimension.id && dimension.id > 0 && dimension.name ? ` | ` : '') +
          (dimension.name ? `${dimension.name}` : '') +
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

  private deleteSelected(dimensionsToRemove: Dimension[]){
    this.httpDeleteUOMsSubscription = this.httpService.deleteDimensions(dimensionsToRemove).subscribe(() => {
      this.toastr.success(`${dimensionsToRemove.length} Currencies deleted`, 'Success');
      const selectedIds = new Set<number>(dimensionsToRemove.map(c => c.id));
      this.dimensions = this.dimensions.filter(c => !selectedIds.has(c.id));
    });
  }

  ngOnDestroy(): void {
    if(this.httpGetUOMsSubscription) this.httpGetUOMsSubscription.unsubscribe();
    if(this.httpSaveUOMsSubscription) this.httpSaveUOMsSubscription.unsubscribe();
    if(this.httpDeleteUOMsSubscription) this.httpDeleteUOMsSubscription.unsubscribe();
  }

}
