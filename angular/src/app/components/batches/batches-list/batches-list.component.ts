import { Component, OnInit } from '@angular/core';
import { Batch, ListResponse, Step } from '../../../models';
import { BaseEditableListComponent } from '../../base/base-editable-list.component';
import { HttpService } from '../../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { MatDialog } from '@angular/material/dialog';
import { finalize, Subscription } from 'rxjs';
import { GridOptions, ValueFormatterParams, CellClickedEvent, ValueGetterParams } from 'ag-grid-community';
import { CommonModule } from '@angular/common';
import { MatGridListModule } from '@angular/material/grid-list';
import { MatPaginatorModule } from '@angular/material/paginator';
import { ToolbarComponent } from '../../partials/toolbar/toolbar.component';
import { AgGridModule } from 'ag-grid-angular';
import { Router } from '@angular/router';
import { environment } from "../../../../environments/environment";
import { BreakpointObserver } from '@angular/cdk/layout';

@Component({
  selector: 'app-batches-list',
  standalone: true,
  imports: [ToolbarComponent, CommonModule, MatGridListModule, MatPaginatorModule, AgGridModule],
  templateUrl: './batches-list.component.html',
  styleUrl: './batches-list.component.scss'
})
export class BatchesListComponent extends BaseEditableListComponent<Batch> implements OnInit  {

  override itemNameSingular: string = 'batch';
  override itemNamePlural: string = 'batches';
  override hasOrderNumber: boolean = false;
  override hasUpdateable: boolean = false;
  listData: Batch[];

  stepsMap: Map<number, Step>
  stepsLoaded: boolean = false;

  totalNumBatches: number;
  pageSize: number = 250;
  pageIndex: number = 0;

  httpGetBatchListSubscription: Subscription;
  httpGetStepsSubscription: Subscription;

  constructor(private httpService: HttpService, private router: Router, toastr: ToastrService, dialog: MatDialog, breakpointObserver: BreakpointObserver){
    super(toastr, dialog, breakpointObserver);

    this.httpGetStepsSubscription = this.httpService.getAllSteps().subscribe((steps: Step[]) => {
      this.stepsMap = new Map( steps.map(s => [s.id, s]) );
      setTimeout(() => this.stepsLoaded = true);
    });
  }

  ngOnInit(): void {
      this.getBatches();
  }

  getBatches(){
    let oldBatches: Batch[] = [];
    this.gridApi?.forEachNode(node => oldBatches.push(node.data as Batch));
    this.gridApi?.setGridOption("loading", true);
    this.httpGetBatchListSubscription = this.httpService.getBatches(this.pageSize, (this.pageIndex * this.pageSize))
      .pipe(finalize(() => this.gridApi?.setGridOption("loading", false)))
      .subscribe((res: ListResponse<Batch>) => {
        this.totalNumBatches = res.totalRows;

        this.listData = [...res.listData];
        this.applyGridTransaction({remove: oldBatches});
        this.applyGridTransaction({add: this.listData});
      });
  }

  paginate(event){
    this.pageIndex = event.pageIndex;
    this.getBatches();
  }

  override getGridOptions(): GridOptions {
    return {
      columnDefs: [
        {
          ...Object.assign({}, this.getDefaultIDColDef(), {headerCheckboxSelection: true, checkboxSelection: true,})
        },
        {
          headerName: 'Name',
          field: 'name',
          filter: 'agTextColumnFilter',
          cellStyle: (_) => { return { color: '#416AD3' } },
          onCellClicked: (event: CellClickedEvent) => this.router.navigate(['/batches', event.data.id])
        },
        {
          headerName: 'Start Step',
          field: 'startStepId',
          filter: 'agTextColumnFilter',
          filterValueGetter: (params: ValueGetterParams) => {
            const step = this.stepsMap?.get(params.data.startStepId);
            return `${step?.orderNumber}. ${step?.name}`;
          },
          valueFormatter: (params: ValueFormatterParams) => {
            const step = this.stepsMap?.get(params.value);
            return `${step?.orderNumber}. ${step?.name}`;
          }
        },
        {
          headerName: 'End Step',
          field: 'endStepId',
          filter: 'agTextColumnFilter',
          filterValueGetter: (params: ValueGetterParams) => {
            const step = this.stepsMap?.get(params.data.endStepId);
            return `${step?.orderNumber}. ${step?.name}`;
          },
          valueFormatter: (params: ValueFormatterParams) => {
            const step = this.stepsMap?.get(params.value);
            return `${step?.orderNumber}. ${step?.name}`;
          }
        }
      ],
      ...this.getDefaultGridParameters()
    } as GridOptions;
  }

  override ngOnDestroy(): void {
      super.ngOnDestroy();
      if(this.httpGetBatchListSubscription) this.httpGetBatchListSubscription.unsubscribe();
      if(this.httpGetStepsSubscription) this.httpGetStepsSubscription.unsubscribe();
  }

}
