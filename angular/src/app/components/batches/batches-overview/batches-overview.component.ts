import { Component } from '@angular/core';
import { ToolbarComponent } from '../../partials/toolbar/toolbar.component';
import { MatGridListModule } from '@angular/material/grid-list';
import { environment } from "../../../../environments/environment";
import { MatCardModule } from '@angular/material/card';
import { MatIconModule } from '@angular/material/icon';
import { HttpService } from '../../../services/http.service';
import { Observable, scan, Subscription } from 'rxjs';
import { BatchOverviewResponse, Step } from '../../../models';
import { ActivatedRoute } from '@angular/router';
import { MatProgressBarModule } from '@angular/material/progress-bar';
import { MatStepperModule } from '@angular/material/stepper';
import { GridOptions, ValueFormatterParams, CellClickedEvent, GetRowIdParams, GridReadyEvent, GridApi } from 'ag-grid-community';
import { AgGridModule } from 'ag-grid-angular';
import { LogsWebSocketService } from '../../../services/logs-web-socket.service';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-batches-overview',
  standalone: true,
  imports: [CommonModule, ToolbarComponent, MatGridListModule, MatCardModule, MatIconModule, MatProgressBarModule, MatStepperModule, AgGridModule],
  templateUrl: './batches-overview.component.html',
  styleUrl: './batches-overview.component.scss'
})
export class BatchesOverviewComponent {

  batchId: number;

  overview: BatchOverviewResponse;
  progress: number;
  overviewLoaded: boolean = false;
  
  logs$: Observable<string[]>;

  stepsMap: Map<number, Step>;
  stepsLoaded: boolean = false;

  pageSize: number = 250;
  pageIndex: number = 0;

  gridApi: GridApi;

  wsLogsSubscription: Subscription;
  httpBatchOverviewSubscription: Subscription;
  httpGetStepsSubscription: Subscription;

  constructor(private route: ActivatedRoute, private httpService: HttpService, private logsService: LogsWebSocketService){}

  ngOnInit(): void {
    this.batchId = new Number(this.route.snapshot.params['id']).valueOf();
    this.getOverview();
    this.connectLogs();

    this.httpGetStepsSubscription = this.httpService.getAllSteps().subscribe((steps: Step[]) => {
      this.stepsMap = new Map( steps.map(s => [s.id, s]) );
      setTimeout(() => this.stepsLoaded = true);
    });
  }

  getOverview() : void {
    this.httpBatchOverviewSubscription = this.httpService.getBatchOverview(this.batchId, this.pageIndex, this.pageIndex).subscribe((batchOverview: BatchOverviewResponse) => {
      this.overview = batchOverview;

      let progress = 100 * ((batchOverview.completed + batchOverview.failed + batchOverview.remaining) / batchOverview.total);
      this.progress = progress > 100 ? 100 : (progress < 0 ? 0 : progress);

      setTimeout(() => this.overviewLoaded = true);
    });
  }

  connectLogs(): void {
    this.logs$ = this.logsService.getLogs().pipe(
      scan((acc: string[], log: string) => {
        if(acc.length > 1000) acc.unshift();
        acc.push(log);
        return acc;
      }, [])
    );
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
          tooltipField: 'celeryTaskId',
          filter: 'agTextColumnFilter',
          cellStyle: (_) => { return { color: '#416AD3' } },
          onCellClicked: (event: CellClickedEvent) => {
            window.open((environment.FLOWER_ORIGIN ?? '/flower') + '/task', '_newtab');
          }
        },
        {
          headerName: 'Report',
          field: 'properties.report_name',
          tooltipField: 'properties.report_name'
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
          field: 'errorNotes',
          tooltipField: 'errorNotes'
        },
        {
          headerName: 'Processing Time (mm:ss:ms)',
          field: 'processingMilliseconds',
          align: 'right',
          valueFormatter: (params: ValueFormatterParams) => {
            if(!params.value) return '';
            const totalSeconds = Math.floor(params.value / 1000);
            const minutes = Math.floor(totalSeconds / 60).toFixed(0).padStart(2, '0');
            const seconds = (totalSeconds % 60).toFixed(0).padStart(2, '0');
            const millis = (params.value % 1000).toFixed(0).padStart(3, '0');
            return `${minutes}:${seconds}:${millis}`;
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
    this.logsService.close();
    if(this.wsLogsSubscription) this.wsLogsSubscription.unsubscribe();
    if(this.httpBatchOverviewSubscription) this.httpBatchOverviewSubscription.unsubscribe();
    if(this.httpGetStepsSubscription) this.httpGetStepsSubscription.unsubscribe();
  }

}
