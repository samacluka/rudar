import { Component, Input } from '@angular/core';
import { AgGridAngular } from 'ag-grid-angular';
import { MatGridListModule } from '@angular/material/grid-list';
import { MatButtonModule } from '@angular/material/button';
import { GridApi, GridOptions, GetRowIdParams, GridReadyEvent, IRowNode, ValueFormatterParams } from 'ag-grid-community';
import { UOM, UOMDimension } from '../../../models';
import { HttpService } from '../../../services/http.service';
import { Observable, Subscription } from 'rxjs';
import { MatDialog, MatDialogRef } from '@angular/material/dialog';
import { ToastrService } from 'ngx-toastr';
import { ConfirmationDialogComponent } from '../../dialogs/confirmation-dialog/confirmation-dialog.component';
import { CommonModule } from '@angular/common';
import { AgSelectComponent } from '../../partials/ag-select/ag-select.component';

@Component({
  selector: 'app-uom-list',
  standalone: true,
  imports: [CommonModule, AgGridAngular, MatGridListModule, MatButtonModule],
  templateUrl: './uom-list.component.html',
  styleUrl: './uom-list.component.scss'
})
export class UomListComponent {

  public uoms: UOM[];
  public uomDimensions: UOMDimension[];
  public uomDimensionsMap: Map<number, string>;
  gridApi: GridApi;
  anySelected: boolean;

  @Input() dimension$: Observable<UOMDimension[]>;

  private dialogRef: MatDialogRef<any> = null;
  private httpGetUOMsSubscription: Subscription;
  private httpSaveUOMsSubscription: Subscription;
  private httpDeleteUOMsSubscription: Subscription;
  private dimensionsSubscription: Subscription;

  constructor(private httpService: HttpService, private dialog: MatDialog, private toastr: ToastrService) {}

  ngOnInit(): void {
    this.httpGetUOMsSubscription = this.httpService.getUOMs().subscribe((uoms: UOM[]) => {
      this.uoms = uoms;
    });

    this.dimensionsSubscription = this.dimension$.subscribe((dimensions: UOMDimension[]) => {
      this.uomDimensions = dimensions;
      this.uomDimensionsMap = new Map( dimensions?.map(c => [c.id, c.name ?? '']) );
    });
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
          cellEditor: 'agTextCellEditor',
          flex: 1
        },
        {
          headerName: 'Symbol',
          field: 'symbol',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agTextCellEditor',
          flex: 1
        },
        {
          headerName: 'UOM Dimension',
          field: 'uomDimensionId',
          editable: true,
          cellEditor: AgSelectComponent,
          cellEditorParams: {
            getOptions: () => this.uomDimensions,
            that: this,
            multiple: false,
            keyField: 'id',
            dispField: 'name'
          },
          valueFormatter: (params: ValueFormatterParams) => {
            return this.uomDimensionsMap?.get(params.value) ?? '';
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

  newId: number = 0;
  addNewRow(){
    let newUOM = {
      id: --this.newId,
      name: '',
      pintName: '',
      symbol: '',
      pintSymbol: '',
      uomDimensionId: null
    } as UOM;

    let applyTransactionParams = { 
      add: [newUOM],
      addIndex: this.gridApi.getDisplayedRowCount()
    };
    
    this.gridApi.applyTransaction(applyTransactionParams);
  }

  saveAll() {
    let allUOMs: UOM[] = [];
    this.gridApi.forEachNode((node, i) => allUOMs.push({...node.data} as UOM));
    this.httpSaveUOMsSubscription = this.httpService.saveUOMs(allUOMs).subscribe((newUOMs: UOM[]) => {
      if(newUOMs.length){
        this.toastr.success(`Successfully saved UOMs`, 'Success');
        this.gridApi.applyTransaction({remove: allUOMs});
        this.gridApi.applyTransaction({add: newUOMs});
      }
      else {
        this.toastr.error(`There was a problem while saving the UOMs`, 'Error');
      }
    });
  }

  openDeleteConfirmationDialog(){
    if(!this.anySelected) return;

    const selected: UOM[] = this.gridApi.getSelectedNodes().map((node: IRowNode) => node.data as UOM);
    let html: string = selected.reduce((acc: string, uom: UOM) => {
      return acc +
          uom.name ? `<li>` +
          (uom.id && uom.id > 0 ? `${uom.id}` : '') +
          (uom.id && uom.id > 0 && uom.name ? ` | ` : '') +
          (uom.name ? `${uom.name}` : '') +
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

  private deleteSelected(uomsToRemove: UOM[]){
    this.httpDeleteUOMsSubscription = this.httpService.deleteUOMs(uomsToRemove).subscribe(() => {
      this.toastr.success(`${uomsToRemove.length} UOM deleted`, 'Success');
      this.gridApi.applyTransaction({ remove: uomsToRemove });
    });
  }

  ngOnDestroy(): void {
    if(this.httpGetUOMsSubscription) this.httpGetUOMsSubscription.unsubscribe();
    if(this.httpSaveUOMsSubscription) this.httpSaveUOMsSubscription.unsubscribe();
    if(this.httpDeleteUOMsSubscription) this.httpDeleteUOMsSubscription.unsubscribe();
    if(this.dimensionsSubscription) this.dimensionsSubscription.unsubscribe();
  }

}
