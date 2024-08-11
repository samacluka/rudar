import { Component } from '@angular/core';
import { HttpService } from '../../services/http.service';
import { Subscription } from 'rxjs';
import { StaticData, Currency, Location, UOM } from '../../models';
import { GridApi, GridOptions, GetRowIdParams, GridReadyEvent, ValueFormatterParams, ISelectCellEditorParams, ICellRendererParams } from 'ag-grid-community';
import { AgGridAngular } from 'ag-grid-angular';
import { MatGridListModule } from '@angular/material/grid-list';
import { MatButtonModule } from '@angular/material/button';
import { ToolbarComponent } from '../partials/toolbar/toolbar.component';
import { AgSelectComponent } from '../partials/ag-select/ag-select.component';

@Component({
  selector: 'app-statics',
  standalone: true,
  imports: [ToolbarComponent, AgGridAngular, MatGridListModule, MatButtonModule],
  templateUrl: './statics.component.html',
  styleUrl: './statics.component.scss'
})
export class StaticsComponent {

  public locations: Location[];
  public currencies: Currency[];
  public uoms: UOM[];

  uomGridApi: GridApi;
  currencyGridApi: GridApi;
  locationGridApi: GridApi;

  numUomsSelected: number;
  numCurrenciesSelected: number;
  numLocationsSelected: number;

  currencyMap: Map<number, string>;

  private httpGetStaticDataSubscription: Subscription;

  constructor(private httpService: HttpService) {}

  ngOnInit(): void {
    this.httpGetStaticDataSubscription = this.httpService.getStaticData().subscribe((data: StaticData) => {
      this.locations = data?.locations;
      this.currencies = data?.currencies;
      this.uoms = data?.uoms;

      this.currencyMap = new Map(
        this.currencies?.map(c => [c.id, c.abbreviation])
      );
    });
  }

  getUomGridOptions(): GridOptions {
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
      onGridReady: (params: GridReadyEvent) => { this.uomGridApi = params.api },
      onSelectionChanged: (_) => this.numUomsSelected = this.uomGridApi.getSelectedRows()?.length,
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
      addIndex: this.currencyGridApi.getDisplayedRowCount()
    };
    
    this.uomGridApi.applyTransaction(applyTransactionParams);
  }

  getCurrenciesGridOptions(): GridOptions {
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
          headerName: 'Abbreviation',
          field: 'abbreviation',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agTextCellEditor'
        },
        {
          headerName: 'Precision',
          field: 'precision',
          filter: 'agNumberColumnFilter',
          editable: true,
          cellEditor: 'agNumberCellEditor'
        }
      ],
      defaultColDef: { flex: 1 },
      getRowId: (params: GetRowIdParams): string => `${params.data.id}`,
      onGridReady: (params: GridReadyEvent) => { this.currencyGridApi = params.api },
      onSelectionChanged: (_) => this.numCurrenciesSelected = this.currencyGridApi.getSelectedRows()?.length,
      rowDragManaged: true,
      rowDragMultiRow: true,
      rowSelection: "multiple",
      suppressRowClickSelection: true,
      singleClickEdit: true
    } as GridOptions;
  }

  createNewCurrency(){
    let newCurrency = {
      name: '',
      abbreviation: '',
      precision: 2
    } as Currency;

    let applyTransactionParams = { 
      add: [newCurrency],
      addIndex: this.currencyGridApi.getDisplayedRowCount()
    };
    
    this.currencyGridApi.applyTransaction(applyTransactionParams);
  }

  getLocationsGridOptions(): GridOptions {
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
      onGridReady: (params: GridReadyEvent) => { this.locationGridApi = params.api },
      onSelectionChanged: (_) => this.numLocationsSelected = this.locationGridApi.getSelectedRows()?.length,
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
      addIndex: this.locationGridApi.getDisplayedRowCount()
    };
    
    this.locationGridApi.applyTransaction(applyTransactionParams);
  }

  ngOnDestroy(): void {
    if(this.httpGetStaticDataSubscription) this.httpGetStaticDataSubscription.unsubscribe();
  }

}
