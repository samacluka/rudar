import { Component } from '@angular/core';
import { ToolbarComponent } from '../../../partials/toolbar/toolbar.component';
import { AgGridAngular } from 'ag-grid-angular';
import { MatGridListModule } from '@angular/material/grid-list';
import { MatButtonModule } from '@angular/material/button';
import { GridApi, GridOptions, GetRowIdParams, GridReadyEvent, ValueFormatterParams } from 'ag-grid-community';
import { StaticData, UOM } from '../../../../models';
import { HttpService } from '../../../../services/http.service';
import { Subscription } from 'rxjs';

@Component({
  selector: 'app-uom-list',
  standalone: true,
  imports: [ToolbarComponent, AgGridAngular, MatGridListModule, MatButtonModule],
  templateUrl: './uom-list.component.html',
  styleUrl: './uom-list.component.scss'
})
export class UomListComponent {

  public uoms: UOM[];
  gridApi: GridApi;
  numSelected: number;

  private httpGetStaticDataSubscription: Subscription;

  constructor(private httpService: HttpService) {}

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
          filter: 'agNumberColumnFilter'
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
          cellEditor: 'agTextCellEditor',
          cellEditorPopup: true,
          flex: 2
        }
      ],
      defaultColDef: { flex: 1 },
      getRowId: (params: GetRowIdParams): string => `${params.data.id}`,
      onGridReady: (params: GridReadyEvent) => { this.gridApi = params.api },
      onSelectionChanged: (_) => this.numSelected = this.gridApi.getSelectedRows()?.length,
      rowDragManaged: true,
      rowDragMultiRow: true,
      rowSelection: "multiple",
      suppressRowClickSelection: true,
      singleClickEdit: true
    } as GridOptions;
  }

  createNewUOM(){
    let newUOM = {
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

  ngOnDestroy(): void {
    if(this.httpGetStaticDataSubscription) this.httpGetStaticDataSubscription.unsubscribe();
  }

}
