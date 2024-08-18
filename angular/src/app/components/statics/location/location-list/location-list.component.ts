import { Component } from '@angular/core';
import { StaticData, Location, Currency } from '../../../../models';
import { HttpService } from '../../../../services/http.service';
import { Subscription } from 'rxjs';
import { GridApi, GridOptions, GetRowIdParams, GridReadyEvent, ValueFormatterParams, IRowNode, ICellEditorParams } from 'ag-grid-community';
import { AgSelectComponent } from '../../../partials/ag-select/ag-select.component';
import { ToolbarComponent } from '../../../partials/toolbar/toolbar.component';
import { AgGridAngular } from 'ag-grid-angular';
import { MatGridListModule } from '@angular/material/grid-list';
import { MatButtonModule } from '@angular/material/button';
import { ConfirmationDialogComponent } from '../../../dialogs/confirmation-dialog/confirmation-dialog.component';
import { MatDialog, MatDialogRef } from '@angular/material/dialog';
import { ToastrService } from 'ngx-toastr';
import { CommonModule } from '@angular/common';


@Component({
  selector: 'app-location-list',
  standalone: true,
  imports: [CommonModule, ToolbarComponent, AgGridAngular, MatGridListModule, MatButtonModule],
  templateUrl: './location-list.component.html',
  styleUrl: './location-list.component.scss'
})
export class LocationListComponent {

  locations: Location[];
  currencies: Currency[];
  gridApi: GridApi;
  anySelected: boolean;
  currencyMap: Map<number, string>;

  private dialogRef: MatDialogRef<any> = null;
  private httpGetStaticDataSubscription: Subscription;
  private httpSaveStaticDataSubscription: Subscription;
  private httpDeleteStaticDataSubscription: Subscription;

  constructor(private httpService: HttpService, private dialog: MatDialog, private toastr: ToastrService) {}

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
          filter: 'agNumberColumnFilter',
          valueFormatter: (params: ValueFormatterParams) => params.data.id > 0 ? params.data.id : ''
        },
        {
          headerName: 'Name',
          field: 'name',
          filter: 'agTextColumnFilter',
          cellEditor: 'agTextCellEditor'
        },
        {
          headerName: 'Currency',
          field: 'currencyId',
          cellEditor: AgSelectComponent,
          cellEditorParams: {
            getOptions: () => this.currencies,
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
    let newLocation = {
      id: --this.newId,
      name: '',
      currencyId: null
    } as Location;

    let applyTransactionParams = { 
      add: [newLocation],
      addIndex: this.gridApi.getDisplayedRowCount()
    };
    
    this.gridApi.applyTransaction(applyTransactionParams);
  }

  saveAll() {
    let allLocations: Location[] = [];
    this.gridApi.forEachNode((node, i) => allLocations.push({...node.data} as Location));
    this.httpSaveStaticDataSubscription = this.httpService.saveStaticData({locations: allLocations} as StaticData).subscribe((staticData: StaticData) => {
      let newLocations: Location[] = staticData?.locations ?? [];
      if(newLocations.length){
        this.toastr.success(`Successfully saved locations`, 'Success');
        this.gridApi.applyTransaction({remove: allLocations});
        this.gridApi.applyTransaction({add: newLocations});
      }
      else {
        this.toastr.error(`There was a problem while saving the locations`, 'Error');
      }
    });
  }

  openDeleteConfirmationDialog(){
    if(!this.anySelected) return;

    const selected: Location[] = this.gridApi.getSelectedNodes().map((node: IRowNode) => node.data as Location);
    let html: string = selected.reduce((acc: string, l: Location) => {
      return acc +
          l.name ? `<li>` +
          (l.id && l.id > 0 ? `${l.id}` : '') +
          (l.id && l.id > 0 && l.name ? ` | ` : '') +
          (l.name ? `${l.name}` : '') +
          `</li>` : '';
    }, "");

    const theseItems = `these locations`;
    const thisItem = `this location`;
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

  private deleteSelected(locationsToRemove: Location[]){
    this.httpDeleteStaticDataSubscription = this.httpService.deleteStaticData({locations: locationsToRemove} as StaticData).subscribe(() => {
      this.toastr.success(`${locationsToRemove.length} Currencies deleted`, 'Success');
      const selectedIds = new Set<number>(locationsToRemove.map(c => c.id));
      this.currencies = this.currencies.filter(c => !selectedIds.has(c.id));
    });
  }

  ngOnDestroy(): void {
    if(this.httpGetStaticDataSubscription) this.httpGetStaticDataSubscription.unsubscribe();
    if(this.httpSaveStaticDataSubscription) this.httpSaveStaticDataSubscription.unsubscribe();
    if(this.httpDeleteStaticDataSubscription) this.httpDeleteStaticDataSubscription.unsubscribe();
  }

}
