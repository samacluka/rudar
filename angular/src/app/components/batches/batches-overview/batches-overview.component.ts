import { Component } from '@angular/core';
import { ToolbarComponent } from '../../partials/toolbar/toolbar.component';
import { MatGridListModule } from '@angular/material/grid-list';
import { environment } from "../../../../environments/environment";
import { MatCardModule } from '@angular/material/card';
import { MatIconModule } from '@angular/material/icon';
import { HttpService } from '../../../services/http.service';
import { Subscription } from 'rxjs';
import { BatchOverviewResponse, Step } from '../../../models';
import { ActivatedRoute } from '@angular/router';
import { MatProgressBarModule } from '@angular/material/progress-bar';
import { MatStepperModule } from '@angular/material/stepper';
import { GridOptions, ValueFormatterParams, CellClickedEvent, GetRowIdParams, GridReadyEvent, GridApi } from 'ag-grid-community';
import { AgGridModule } from 'ag-grid-angular';

@Component({
  selector: 'app-batches-overview',
  standalone: true,
  imports: [ToolbarComponent, MatGridListModule, MatCardModule, MatIconModule, MatProgressBarModule, MatStepperModule, AgGridModule],
  templateUrl: './batches-overview.component.html',
  styleUrl: './batches-overview.component.scss'
})
export class BatchesOverviewComponent {

  batchId: number;

  overview: BatchOverviewResponse;
  progress: number;
  overviewLoaded: boolean = false;

  stepsMap: Map<number, Step>;
  stepsLoaded: boolean = false;

  pageSize: number = 250;
  pageIndex: number = 0;

  gridApi: GridApi;

  batchOverviewSubscription: Subscription;
  httpGetStepsSubscription: Subscription;

  constructor(private route: ActivatedRoute, private httpService: HttpService){}

  ngOnInit(): void {
    this.batchId = new Number(this.route.snapshot.params['id']).valueOf();
    this.getOverview();
  }

  getOverview() : void {
    this.batchOverviewSubscription = this.httpService.getBatchOverview(this.batchId, this.pageIndex, this.pageIndex).subscribe((batchOverview: BatchOverviewResponse) => {
      this.overview = batchOverview;

      let progress = (batchOverview.completed + batchOverview.failed + batchOverview.remaining) / batchOverview.total;
      this.progress = progress > 100 ? 100 : (progress < 0 ? 0 : progress);

      setTimeout(() => this.overviewLoaded = true);
    });

    this.httpGetStepsSubscription = this.httpService.getAllSteps().subscribe((steps: Step[]) => {
      this.stepsMap = new Map( steps.map(s => [s.id, s]) );
      setTimeout(() => this.stepsLoaded = true);
    });
  }

  getFlowerLink(): string { 
    return (environment.FLOWER_ORIGIN ?? '/flower') + '/task';
  }

  getGridOptions(): GridOptions {
    return {
      columnDefs: [
        {
          headerName: 'ID',
          field: 'id',
          filter: 'agNumberColumnFilter',
          valueFormatter: (params: ValueFormatterParams) => params.data.id > 0 ? params.data.id : ''
        },
        {
          headerName: 'Status',
          field: 'properties.task_status_name'
        },
        {
          headerName: 'Flower ID',
          field: 'celeryTaskId',
          filter: 'agTextColumnFilter',
          cellStyle: (_) => { return { color: '#416AD3' } },
          onCellClicked: (event: CellClickedEvent) => {
            window.open((environment.FLOWER_ORIGIN ?? '/flower') + '/task', '_newtab');
          }
        },
        {
          headerName: 'Report',
          field: 'properties.report_name'
        },
        {
          headerName: 'Last Completed Step',
          field: 'properties.last_completed_step_id',
          valueFormatter: (params: ValueFormatterParams) => {
            const step = this.stepsMap?.get(params.value);
            if(!step) return '';
            return `${step?.orderNumber}. ${step?.name}`;
          }
        },
        {
          headerName: 'Error Notes',
          field: 'errorNotes'
        },
        {
          headerName: 'Processing Time (mm:ss)',
          field: 'processingMilliseconds',
          align: 'right',
          valueFormatter: (params: ValueFormatterParams) => {
            if(!params.value) return '';
            const totalSeconds = params.value / 1000;
            const minutes = (totalSeconds / 60).toFixed(0).padStart(2, '0');
            const seconds = (totalSeconds % 60).toFixed(0).padStart(2, '0');
            return `${minutes}:${seconds}`;
          }
        },
        {
          headerName: 'Processing Cost (USD)',
          field: 'processingCost',
          align: 'right'
        }
      ],
      defaultColDef: { flex: 1 },
        getRowId: (params: GetRowIdParams): string => `${params.data.id}`,
        onGridReady: (params: GridReadyEvent) => { this.gridApi = params.api },
        tooltipShowDelay: 0,
        tooltipHideDelay: 3000,
        tooltipMouseTrack: true
    } as GridOptions;
  }

  ngOnDestroy(): void {
    if(this.batchOverviewSubscription) this.batchOverviewSubscription.unsubscribe();
    if(this.httpGetStepsSubscription) this.httpGetStepsSubscription.unsubscribe();
  }

}
