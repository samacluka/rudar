import { Component } from '@angular/core';
import { HttpService } from '../../../../services/http.service';
import { Subscription } from 'rxjs';
import { StaticData, Currency } from '../../../../models';
import { GridApi, GridOptions, GetRowIdParams, GridReadyEvent, IRowNode, ValueFormatterParams } from 'ag-grid-community';
import { AgGridAngular } from 'ag-grid-angular';
import { MatGridListModule } from '@angular/material/grid-list';
import { MatButtonModule } from '@angular/material/button';
import { ToolbarComponent } from '../../../partials/toolbar/toolbar.component';
import { ConfirmationDialogComponent } from '../../../dialogs/confirmation-dialog/confirmation-dialog.component';
import { ToastrService } from 'ngx-toastr';
import { MatDialog, MatDialogRef } from '@angular/material/dialog';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-currency-list',
  standalone: true,
  imports: [CommonModule, ToolbarComponent, AgGridAngular, MatGridListModule, MatButtonModule],
  templateUrl: './currency-list.component.html',
  styleUrl: './currency-list.component.scss'
})
export class CurrencyListComponent {

  currencies: Currency[];
  gridApi: GridApi;
  anySelected: boolean;

  private dialogRef: MatDialogRef<any> = null;
  private httpGetStaticDataSubscription: Subscription;
  private httpSaveStaticDataSubscription: Subscription;
  private httpDeleteStaticDataSubscription: Subscription;

  constructor(private httpService: HttpService, private dialog: MatDialog, private toastr: ToastrService) {}

  ngOnInit(): void {
    this.httpGetStaticDataSubscription = this.httpService.getStaticData().subscribe((data: StaticData) => {
      this.currencies = data?.currencies;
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
          headerName: 'Abbreviation',
          field: 'abbreviation',
          filter: 'agTextColumnFilter',
          cellEditor: 'agTextCellEditor'
        },
        {
          headerName: 'Precision',
          field: 'precision',
          filter: 'agNumberColumnFilter',
          cellEditor: 'agNumberCellEditor'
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
    let newCurrency = {
      id: --this.newId,
      name: '',
      abbreviation: '',
      precision: 2
    } as Currency;

    let applyTransactionParams = { 
      add: [newCurrency],
      addIndex: this.gridApi.getDisplayedRowCount()
    };
    
    this.gridApi.applyTransaction(applyTransactionParams);
  }

  
  saveAll() {
    let allCurrencies: Currency[] = [];
    this.gridApi.forEachNode((node, i) => allCurrencies.push({...node.data} as Currency));
    let staticData = { currencies: allCurrencies } as StaticData;
    this.httpSaveStaticDataSubscription = this.httpService.saveStaticData(staticData).subscribe((staticData: StaticData) => {
      let newCurrencies: Currency[] = staticData?.currencies ?? [];
      if(newCurrencies.length){
        this.toastr.success(`Successfully saved currencies`, 'Success');
        this.gridApi.applyTransaction({remove: allCurrencies});
        this.gridApi.applyTransaction({add: newCurrencies});
      }
      else {
        this.toastr.error(`There was a problem while saving the currencies`, 'Error');
      }
    });
  }

  openDeleteConfirmationDialog(){
    if(!this.anySelected) return;

    const selected: Currency[] = this.gridApi.getSelectedNodes().map((node: IRowNode) => node.data as Currency);
    let html: string = selected.reduce((acc: string, c: Currency) => {
      return acc +
        c.name ? `<li>` +
        (c.id && c.id > 0 ? `${c.id}` : '') +
        (c.id && c.id > 0 && c.name ? ` | ` : '') +
        (c.name ? `${c.name}` : '') +
        `</li>` : '';
    }, "");

    const theseItems = `these currencies`;
    const thisItem = `this currency`;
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

  private deleteSelected(currenciesToRemove: Currency[]){
    this.httpDeleteStaticDataSubscription = this.httpService.deleteStaticData({currencies: currenciesToRemove} as StaticData).subscribe(() => {
      this.toastr.success(`${currenciesToRemove.length} Currencies deleted`, 'Success');
      const selectedIds = new Set<number>(currenciesToRemove.map(c => c.id));
      this.currencies = this.currencies.filter(c => !selectedIds.has(c.id));
    });
  }

  ngOnDestroy(): void {
    if(this.httpGetStaticDataSubscription) this.httpGetStaticDataSubscription.unsubscribe();
    if(this.httpSaveStaticDataSubscription) this.httpSaveStaticDataSubscription.unsubscribe();
    if(this.httpDeleteStaticDataSubscription) this.httpDeleteStaticDataSubscription.unsubscribe();
  }

}
