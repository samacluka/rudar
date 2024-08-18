import { Component } from '@angular/core';
import { ToolbarComponent } from '../../../partials/toolbar/toolbar.component';
import { AgGridAngular } from 'ag-grid-angular';
import { MatGridListModule } from '@angular/material/grid-list';
import { MatButtonModule } from '@angular/material/button';
import { GridApi, GridOptions, GetRowIdParams, GridReadyEvent, IRowNode, ValueFormatterParams } from 'ag-grid-community';
import { StaticData, UOM } from '../../../../models';
import { HttpService } from '../../../../services/http.service';
import { Subscription } from 'rxjs';
import { MatDialog, MatDialogRef } from '@angular/material/dialog';
import { ToastrService } from 'ngx-toastr';
import { ConfirmationDialogComponent } from '../../../dialogs/confirmation-dialog/confirmation-dialog.component';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-uom-list',
  standalone: true,
  imports: [CommonModule, ToolbarComponent, AgGridAngular, MatGridListModule, MatButtonModule],
  templateUrl: './uom-list.component.html',
  styleUrl: './uom-list.component.scss'
})
export class UomListComponent {

  public uoms: UOM[];
  gridApi: GridApi;
  anySelected: boolean;

  private dialogRef: MatDialogRef<any> = null;
  private httpGetStaticDataSubscription: Subscription;
  private httpSaveStaticDataSubscription: Subscription;
  private httpDeleteStaticDataSubscription: Subscription;

  constructor(private httpService: HttpService, private dialog: MatDialog, private toastr: ToastrService) {}

  ngOnInit(): void {
    this.httpGetStaticDataSubscription = this.httpService.getStaticData().subscribe((data: StaticData) => {
      this.uoms = data?.uoms;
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
          headerName: 'Abbreviation',
          field: 'abbreviation',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agTextCellEditor',
          flex: 1
        },
        {
          headerName: 'Description',
          field: 'description',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agLargeTextCellEditor',
          cellEditorPopup: true,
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
    let newUOM = {
      id: --this.newId,
      name: '',
      abbreviation: '',
      description: ''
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
    this.httpSaveStaticDataSubscription = this.httpService.saveStaticData({uoms: allUOMs} as StaticData).subscribe((staticData: StaticData) => {
      let newUOMs: UOM[] = staticData?.uoms ?? [];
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
    this.httpDeleteStaticDataSubscription = this.httpService.deleteStaticData({uoms: uomsToRemove} as StaticData).subscribe(() => {
      this.toastr.success(`${uomsToRemove.length} Currencies deleted`, 'Success');
      const selectedIds = new Set<number>(uomsToRemove.map(c => c.id));
      this.uoms = this.uoms.filter(c => !selectedIds.has(c.id));
    });
  }

  ngOnDestroy(): void {
    if(this.httpGetStaticDataSubscription) this.httpGetStaticDataSubscription.unsubscribe();
    if(this.httpSaveStaticDataSubscription) this.httpSaveStaticDataSubscription.unsubscribe();
    if(this.httpDeleteStaticDataSubscription) this.httpDeleteStaticDataSubscription.unsubscribe();
  }

}
