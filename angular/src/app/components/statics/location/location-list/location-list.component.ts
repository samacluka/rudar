import { Component } from '@angular/core';
import { StaticData, Location, Currency } from '../../../../models';
import { HttpService } from '../../../../services/http.service';
import { Subscription } from 'rxjs';
import { GridApi, GridOptions, GetRowIdParams, GridReadyEvent, ValueFormatterParams } from 'ag-grid-community';
import { AgSelectComponent } from '../../../partials/ag-select/ag-select.component';
import { ToolbarComponent } from '../../../partials/toolbar/toolbar.component';
import { AgGridAngular } from 'ag-grid-angular';
import { MatGridListModule } from '@angular/material/grid-list';
import { MatButtonModule } from '@angular/material/button';


@Component({
  selector: 'app-location-list',
  standalone: true,
  imports: [ToolbarComponent, AgGridAngular, MatGridListModule, MatButtonModule],
  templateUrl: './location-list.component.html',
  styleUrl: './location-list.component.scss'
})
export class LocationListComponent {

  locations: Location[];
  currencies: Currency[];
  gridApi: GridApi;
  numSelected: number;
  currencyMap: Map<number, string>;

  private httpGetStaticDataSubscription: Subscription;

  constructor(private httpService: HttpService) {}

  ngOnInit(): void {
    this.httpGetStaticDataSubscription = this.httpService.getStaticData().subscribe((data: StaticData) => {
      this.locations = data?.locations;
      this.currencies = data?.currencies;

      this.currencyMap = new Map(
        data?.currencies?.map(c => [c.id, c.abbreviation])
      );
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
          cellEditor: 'agTextCellEditor'
        },
        {
          headerName: 'Currency',
          field: 'currencyId',
          editable: true,
          cellEditor: AgSelectComponent,
          cellEditorParams: {
            getOptions: () => {
              return [...(this.currencies ?? [])];
            },
            that: this,
            multiple: false,
            keyField: 'id',
            dispField: 'abbreviation'
          },
          valueFormatter: (params: ValueFormatterParams) => {
            return this.currencyMap.get(params.value);
          }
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

  createNewLocation(){
    let newLocation = {
      name: '',
      currencyId: null
    } as Location;

    let applyTransactionParams = { 
      add: [newLocation],
      addIndex: this.gridApi.getDisplayedRowCount()
    };
    
    this.gridApi.applyTransaction(applyTransactionParams);
  }

  ngOnDestroy(): void {
    if(this.httpGetStaticDataSubscription) this.httpGetStaticDataSubscription.unsubscribe();
  }

}
