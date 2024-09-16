import { Component, ElementRef, ViewChild } from '@angular/core';
import { ToolbarComponent } from '../../partials/toolbar/toolbar.component';
import { MatGridListModule } from '@angular/material/grid-list';
import { environment } from "../../../../environments/environment";
import { MatCardModule } from '@angular/material/card';
import { MatIconModule } from '@angular/material/icon';
import { HttpService } from '../../../services/http.service';
import { Observable, scan, Subscription } from 'rxjs';
import { BatchOverviewResponse, Step, Task, TASK_STATUS } from '../../../models';
import { ActivatedRoute, Router } from '@angular/router';
import { MatProgressBarModule } from '@angular/material/progress-bar';
import { MatStepperModule } from '@angular/material/stepper';
import { GridOptions, ValueFormatterParams, CellClickedEvent, CellClassParams, GetRowIdParams, GridReadyEvent, GridApi } from 'ag-grid-community';
import { AgGridModule } from 'ag-grid-angular';
import { LogsWebSocketService } from '../../../services/logs-web-socket.service';
import { CommonModule } from '@angular/common';
import { MatButtonModule } from '@angular/material/button';
import { MatPaginatorModule } from '@angular/material/paginator';

@Component({
  selector: 'app-batches-overview',
  standalone: true,
  imports: [CommonModule, ToolbarComponent, MatGridListModule, MatCardModule, MatButtonModule, MatIconModule, MatProgressBarModule, MatStepperModule, AgGridModule, MatPaginatorModule],
  templateUrl: './batches-overview.component.html',
  styleUrl: './batches-overview.component.scss'
})
export class BatchesOverviewComponent {

  batchId: number;

  overview: BatchOverviewResponse;
  progress: number;
  overviewLoaded: boolean = false;
  
  @ViewChild('logsContainer') private logsContainer?: ElementRef;
  autoScroll: boolean = true;
  logs$: Observable<string[]>;

  stepsMap: Map<number, Step>;
  stepsLoaded: boolean = false;

  pageSize: number = 250;
  pageIndex: number = 0;

  gridApi: GridApi;

  wsLogsSubscription: Subscription;
  httpBatchOverviewSubscription: Subscription;
  httpGetStepsSubscription: Subscription;

  constructor(private route: ActivatedRoute, private httpService: HttpService, private router: Router, private logsService: LogsWebSocketService){}

  ngAfterViewChecked() {
    if (this.autoScroll) {
      this.scrollToBottom();
    }
  }

  ngOnInit(): void {
    this.batchId = new Number(this.route.snapshot.params['id']).valueOf();
    this.getOverview();

    this.httpGetStepsSubscription = this.httpService.getAllSteps().subscribe((steps: Step[]) => {
      this.stepsMap = new Map( steps.map(s => [s.id, s]) );
      setTimeout(() => this.stepsLoaded = true);
    });
  }

  getOverview() : void {
    this.httpBatchOverviewSubscription = this.httpService.getBatchOverview(this.batchId, this.pageSize, (this.pageIndex * this.pageSize)).subscribe((batchOverview: BatchOverviewResponse) => {
      this.overview = batchOverview;
      this.gridApi?.applyTransaction({update: this.overview?.tasks?.listData});

      let progress = 100 * ((batchOverview.completed + batchOverview.failed) / batchOverview.total);
      this.progress = progress > 100 ? 100 : (progress < 0 ? 0 : progress);

      setTimeout(() => this.overviewLoaded = true);
    });
  }

  paginate(event){
    this.pageIndex = event.pageIndex;
    this.getOverview();
  }

  connectLogs(): void {
    this.logsService.connect();
    this.logs$ = this.logsService.getLogs().pipe(
      scan((acc: string[], log: string) => {
        if(acc.length > 1000) acc.unshift();
        acc.push(log);
        this.setAutoscroll();
        return acc;
      }, [])
    );
  }

  private scrollToBottom(): void {
    if(!this.logsContainer) return;
    this.logsContainer.nativeElement.scrollTop = this.logsContainer.nativeElement.scrollHeight;
  }

  private setAutoscroll(): void {
    if(!this.logsContainer) {
      this.autoScroll = false;
      return;
    }

    const threshold = 100; // px
    const position = this.logsContainer.nativeElement.scrollTop + this.logsContainer.nativeElement.offsetHeight;
    const height = this.logsContainer.nativeElement.scrollHeight;
    this.autoScroll = position >= height - threshold;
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
          cellStyle: (params: CellClassParams) => {
            if(params.data.taskStatusId !== TASK_STATUS.QUEUED){
              return { color: '#416AD3' };
            }
            return { color: '' };
          },
          onCellClicked: (event: CellClickedEvent) => {
            if(event.data.taskStatusId !== TASK_STATUS.QUEUED){
              window.open((environment.FLOWER_ORIGIN ?? '/flower') + `task/${event.data.celeryTaskId}`, '_newtab');
            }
          }
        },
        {
          headerName: 'Report',
          field: 'properties.report_name',
          tooltipField: 'properties.report_name',
          cellStyle: (params: CellClassParams) => {
            if(!!params.data.reportId){
              return { color: '#416AD3' };
            }
            return { color: '' };
          },
          onCellClicked: (event: CellClickedEvent) => {
            console.log(event);
            if(!!event.data.reportId){
              this.router.navigate(['/reports', event.data.reportId]);
            }
          }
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
