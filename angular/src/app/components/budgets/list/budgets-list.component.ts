import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { HttpService } from "../../../services/http.service";
import { Budget, Currency, Location } from "../../../models";
import {Subscription} from "rxjs";
import { MatGridListModule } from '@angular/material/grid-list';
import { MatButtonModule } from "@angular/material/button";
import { ConfirmationDialogComponent } from '../../dialogs/confirmation-dialog/confirmation-dialog.component';
import { MatDialogModule, MatDialogRef, MatDialog } from '@angular/material/dialog';
import { Router, RouterLink } from '@angular/router';
import { ToastrService } from 'ngx-toastr';
import { ToolbarComponent } from '../../partials/toolbar/toolbar.component';
import { StaticService } from '../../../services/static.service';
import { AgGridAngular } from 'ag-grid-angular';
import { GridApi, GridOptions, GetRowIdParams, GridReadyEvent, ICellRendererParams, ValueGetterParams, ValueFormatterParams, CellClickedEvent, IRowNode } from 'ag-grid-community';

@Component({
  selector: 'app-budgets-list',
  standalone: true,
  imports: [CommonModule, MatGridListModule, MatDialogModule, MatButtonModule, RouterLink, ToolbarComponent, AgGridAngular],
  templateUrl: './budgets-list.component.html',
  styleUrls: ['./budgets-list.component.scss']
})
export class BudgetsListComponent implements OnInit {

  public budgets: Budget[];
  private dialogRef: MatDialogRef<any> = null;
  private gridApi: GridApi;
  public numSelected: number;
  
  public locations: Location[];
  public locationsMap: Map<number, Location>;
  public currencies: Currency[];
  public currenciesMap: Map<number, Currency>;

  private httpGetBudgetListSubscription: Subscription;
  private staticDataHttpSubscription: Subscription;
  private locationsStaticServiceSubscription: Subscription;
  private currenciesStaticServiceSubscription: Subscription;

  constructor(private httpService: HttpService, private dialog: MatDialog, private router: Router, private toastr: ToastrService, private staticService: StaticService) {}

  ngOnInit(): void {
    this.getBudgets();
    this.getStaticData();
  }

  private getBudgets(){
    this.httpGetBudgetListSubscription = this.httpService.getBudgetList().subscribe((budgets) => {
      this.budgets = budgets;
    });
  }

  private getStaticData(){
    if(!this.staticService.getLocations() || !this.staticService.getCurrencies()){
      this.staticDataHttpSubscription = this.httpService.getStaticData().subscribe(() => {});
    }

    this.locationsStaticServiceSubscription = this.staticService.locations.subscribe(locations => {
      this.locations = locations;
      this.locationsMap = new Map<number, Location>();
      for(const location of locations){
        this.locationsMap.set(location.id, location);
      }
    });

    this.currenciesStaticServiceSubscription = this.staticService.currencies.subscribe(currencies => {
      this.currencies = currencies;
      this.currenciesMap = new Map<number, Currency>();
      for(const currency of currencies){
        this.currenciesMap.set(currency.id, currency);
      }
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
          field: 'title',
          filter: 'agTextColumnFilter',
          cellStyle: (_) => { return { color: '#416AD3' } },
          onCellClicked: (event: CellClickedEvent) => this.router.navigate(['/budgets', event.data.id])
        },
        {
          headerName: 'Budget Total',
          field: 'total',
          type: 'rightAligned', 
          filter: 'agNumberColumnFilter',
          cellRenderer: (params: ICellRendererParams) => `${ params.value } <small>${ this.currenciesMap?.get(this.locationsMap?.get(params.data.locationId)?.currencyId)?.abbreviation ?? '' }</small>`
        },
        {
          headerName: 'Location',
          field: 'locationId',
          filter: 'agTextColumnfilter',
          valueGetter: (params: ValueGetterParams) => this.locationsMap?.get(params.data.locationId)?.name
        },
        {
          headerName: 'Is Template',
          field: 'isTemplate',
          filter: 'agTextColumnfilter',
          valueGetter: (params: ValueGetterParams) => params.data.isTemplate ? 'Yes' : 'No'
        }
      ],
      defaultColDef: { flex: 1 },
      getRowId: (params: GetRowIdParams): string => `${params.data.id}`,
      onGridReady: (params: GridReadyEvent) => { this.gridApi = params.api },
      onSelectionChanged: (_) => this.numSelected = this.gridApi.getSelectedRows()?.length,
      rowDragManaged: true,
      rowDragMultiRow: true,
      rowSelection: "multiple",
      suppressRowClickSelection: true
    } as GridOptions;
  }

  createNewBudget(){
    this.router.navigate(['/budgets', 'create']);
  }

  openDeleteBudgetsConfirmationDialog(){
    if(this.numSelected === 0) return;

    const selectedBudgets: Budget[] = this.gridApi.getSelectedNodes().map((node: IRowNode) => node.data as Budget);
    let html: string = selectedBudgets.reduce((acc: string, budget: Budget) => {
      return acc +
        `<li>` +
        (budget.id ? `${budget.id}` : '') +
        (budget.id && budget.title ? ` | ` : '') +
        (budget.title ? `${budget.title}` : '') +
        `</li>`;
    }, "");

    const theseItems = `these budgets`;
    const thisItem = `this budget`;
    const message = `Are you sure you would like to delete ${selectedBudgets.length > 1 ? theseItems : thisItem}?`;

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
            this.deleteSelectedBudgets(selectedBudgets);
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

  private deleteSelectedBudgets(budgetsToRemove: Array<Budget>){
    this.httpService.deleteBudgets(budgetsToRemove).subscribe((success) => {
      if(success){
        this.toastr.success(`${budgetsToRemove.length} Budget(s) deleted`, 'Success');
        const selectedBudgetIds = new Set<number>(budgetsToRemove.map(budget => budget.id));
        this.budgets = this.budgets.filter(budget => !selectedBudgetIds.has(budget.id));
      }
      else {
        this.toastr.error(`There was a problem while deleting budgets`, 'Error');
      }
    });
  }

  ngOnDestroy(): void {
    if(this.httpGetBudgetListSubscription) this.httpGetBudgetListSubscription.unsubscribe();
    if(this.staticDataHttpSubscription) this.staticDataHttpSubscription.unsubscribe();
    if(this.locationsStaticServiceSubscription) this.locationsStaticServiceSubscription.unsubscribe();
    if(this.currenciesStaticServiceSubscription) this.currenciesStaticServiceSubscription.unsubscribe();
  }

}
