import { Component, ElementRef, ViewChild } from '@angular/core';
import { ToolbarComponent } from '../../partials/toolbar/toolbar.component';
import { MatGridListModule } from '@angular/material/grid-list';
import { MatCardModule } from '@angular/material/card';
import { MatIconModule } from '@angular/material/icon';
import { HttpService } from '../../../services/http.service';
import { Observable, scan, shareReplay, Subject, Subscription, take, takeUntil } from 'rxjs';
import { BatchOverviewResponse, Step, Task, TASK_STATUS } from '../../../models';
import { ActivatedRoute, Router } from '@angular/router';
import { MatProgressBarModule } from '@angular/material/progress-bar';
import { GridOptions, ValueFormatterParams, ValueGetterParams, CellClickedEvent, CellClassParams, GetRowIdParams, GridReadyEvent, GridApi, IRowNode, HeaderCheckboxSelectionCallbackParams, CheckboxSelectionCallbackParams, RowNode } from 'ag-grid-community';
import { AgGridModule } from 'ag-grid-angular';
import { LogsWebSocketService } from '../../../services/logs-web-socket.service';
import { CommonModule } from '@angular/common';
import { MatButtonModule } from '@angular/material/button';
import { MatPaginatorModule } from '@angular/material/paginator';
import { ToastrService } from 'ngx-toastr';
import { ConfirmationDialogComponent } from '../../dialogs/confirmation-dialog/confirmation-dialog.component';
import { MatDialog, MatDialogRef } from '@angular/material/dialog';
import { MatTooltipModule } from '@angular/material/tooltip';
import { BreakpointObserver, Breakpoints } from '@angular/cdk/layout';
import { BooleanFilter } from '../../../utils/ag-grid-utils';
import { CheckboxCellComponent } from '../../partials/checkbox-cell.component';
import { WebSocketSubject } from 'rxjs/webSocket';
import { GeneralUtil } from '../../../utils/general-util';
import { MatExpansionModule } from '@angular/material/expansion';

@Component({
    selector: 'app-batches-overview',
    imports: [CommonModule, ToolbarComponent, MatGridListModule, MatCardModule, MatButtonModule, MatIconModule, MatProgressBarModule, MatTooltipModule, AgGridModule, MatPaginatorModule, MatExpansionModule],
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
  progressAtStartLessThan100;
  private socket$: WebSocketSubject<any>;
  private destroyLog$ = new Subject<void>();

  stepsMap: Map<number, Step>;
  stepsLoaded: boolean = false;

  pageSize: number = 250;
  pageIndex: number = 0;

  gridApi: GridApi;
  
  anySelected: boolean;
  dialogRef: MatDialogRef<any> = null;

  isSmallScreen: boolean;

  wsLogsSubscription: Subscription;
  socketSubscription: Subscription;
  breakpointObserverSubscription: Subscription;
  httpBatchOverviewSubscription: Subscription;
  httpCancelBatchSubscription: Subscription;
  httpCancelTasksSubscription: Subscription;
  httpGetStepsSubscription: Subscription;
  httpToggleReviewedSubscription: Subscription;

  private specialOperations: Map<string, Function> = new Map([['#$&100', GeneralUtil.debounce(this.getOverview.bind(this), 15 * 1000)]]);

  constructor(private route: ActivatedRoute, private httpService: HttpService, private toastr: ToastrService, private router: Router, private logsService: LogsWebSocketService,  protected dialog: MatDialog, private breakpointObserver: BreakpointObserver){}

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

    this.breakpointObserverSubscription = this.breakpointObserver.observe([Breakpoints.XSmall, Breakpoints.Small, Breakpoints.Handset]).subscribe(result => {
      this.isSmallScreen = result.matches;
    });
  }

  getOverview() : void {
    this.httpBatchOverviewSubscription = this.httpService.getBatchOverview(this.batchId, this.pageSize, (this.pageIndex * this.pageSize)).subscribe((batchOverview: BatchOverviewResponse) => {
      this.overview = batchOverview;
      this.gridApi?.applyTransaction({update: this.overview?.tasks?.listData});

      let progress = 100 * ((batchOverview.cancelled + batchOverview.completed + batchOverview.failed) / batchOverview.total);
      progress = progress > 100 ? 100 : (progress < 0 ? 0 : progress);
      this.progress = this.roundToPrecision(progress, 2);

      if(this.progressAtStartLessThan100 === undefined) {
        if(progress < 100) this.connectLogs();
        this.progressAtStartLessThan100 = (progress < 100);
      }

      setTimeout(() => this.overviewLoaded = true);
    });
  }

  roundToPrecision(value: number, precision: number, base: number = 10): number {
    const denominator: number = Math.pow(base, precision);
    const numerator: number = value * denominator;
    return Math.round(numerator) / denominator;
  }

  paginate(event){
    this.pageIndex = event.pageIndex;
    this.getOverview();
  }

  openCancelConfirmationDialog(wholeBatch: boolean = false): void {
    this.dialogRef = this.dialog.open(ConfirmationDialogComponent, {
      data: {
        title: `Cancel?`,
        message: `Are you sure you would like to cancel ${wholeBatch ? 'this batch' : 'these tasks'}?`,
        confirm: {
          text: `Yes, cancel`,
          callback: () => {
            if(wholeBatch){
              this.cancelBatch();
            }
            else {
              this.cancelTasks();
            }
          },
          that: this,
          args: []
        },
        cancel: {
          text: `No, abort`,
          callback: () => {
            this.dialogRef.close();
          },
          that: this,
          args: []
        }
      }
    });
  }

  cancelBatch(): void {
    this.httpCancelBatchSubscription = this.httpService.cancelBatch(this.batchId).subscribe((success: Boolean) => {
      if(success) this.toastr.success('Successfully cancelled batch');
      else this.toastr.error('There was a problem while cancelling the batch');
      this.getOverview();
    });
  }

  cancelTasks(): void {
    const selected: Task[] = this.gridApi.getSelectedNodes().map((node: IRowNode) => node.data as Task);
    this.httpCancelTasksSubscription = this.httpService.cancelTasks(selected).subscribe((success: Boolean) => {
      if(success) this.toastr.success('Successfully cancelled tasks');
      else this.toastr.error('There was a problem while cancelling the tasks');
      this.getOverview();
    });
  }

  connectLogs(): void {
    if(this.logs$) return;

    this.socket$ = this.logsService.connect(this.batchId);
    this.logs$ = this.socket$.asObservable().pipe(
      scan((acc: string[], log: string) => {
        const key: string = log.slice(-6);
        if(this.specialOperations.has(key)){
          this.specialOperations.get(key).call(undefined);
          return acc;
        }

        if(acc.length > 1000) acc.unshift();
        acc.push(log);

        this.setAutoscroll();
        
        return acc;
      }, []),
      shareReplay(1),
      takeUntil(this.destroyLog$)
    );

    // Subscribe to activate
    this.socketSubscription = this.logs$.subscribe(() => { /* DNGN */ });
  }

  copyLogsToClipboard() {
    this.logs$.pipe(take(1)).subscribe((logs: string[]) => {
      if (logs && logs.length > 0) {
        const text = logs.join('\n');
        navigator.clipboard.writeText(text)
          .then(() => {
            this.toastr.success(`Succesfully copied ${logs.length} logs to clipboard.`, 'Copied');
          })
          .catch(err => {
            this.toastr.error(`Failed to copy logs to clipboard. Try again.`, 'Failed to Copy');
            console.error('Failed to copy logs:', err);
          });
      }
    });
  }

  rerunBatch(): void {
    this.router.navigate(['reports'], {queryParams: {
      rjson: this.overview.batch.requestJson
    }});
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

  getPromptGridOptions(): GridOptions {
    return {
      columnDefs: [
        {
          headerName: 'ID',
          field: 'id',
          filter: 'agNumberColumnFilter',
        },
        {
          headerName: 'Name',
          field: 'name',
          filter: 'agTextColumnFilter',
          flex: 2
        },
        {
          headerName: 'Text',
          field: 'name',
          filter: 'agTextColumnFilter',
          flex: 4
        }
      ],
      defaultColDef: { flex: 1, minWidth: 200, suppressMovable: this.isSmallScreen },
      getRowId: (params: GetRowIdParams): string => `${params.data.id}`,
      suppressRowClickSelection: true,
    } as GridOptions;
  }

  getTaskGridOptions(): GridOptions {
    return {
      columnDefs: [
        {
          headerName: 'ID',
          field: 'id',
          filter: 'agNumberColumnFilter',
          headerCheckboxSelection: (params: HeaderCheckboxSelectionCallbackParams) => this.progress !== 100,
          checkboxSelection: (params: CheckboxSelectionCallbackParams) => {
            return params.node.data.taskStatusId == TASK_STATUS.QUEUED || params.node.data.taskStatusId == TASK_STATUS.EXECUTING;
          },
          width: 125,
          minWidth: 125,
          maxWidth: 125
        },
        {
          headerName: 'Reviewed',
          cellDataType: 'boolean',
          field: 'reviewed',
          filter: 'agNumberColumnFilter',
          filterParams: BooleanFilter,
          cellRenderer: CheckboxCellComponent,
          cellStyle: {
            'display': 'flex',
            'justify-content': 'flex-start',
            'align-items': 'center',
            'line-height': '0px'
          },
          width: 125,
          minWidth: 125,
          maxWidth: 125
        },
        {
          headerName: 'Status',
          headerTooltip: 'Status',
          field: 'properties.task_status_name',
          filter: 'agTextColumnFilter',
          width: 150,
          minWidth: 150,
          maxWidth: 150
        },
        {
          headerName: 'Report',
          headerTooltip: 'Report',
          field: 'properties.report_name',
          tooltipField: 'properties.report_name',
          filter: 'agTextColumnFilter',
          cellStyle: (params: CellClassParams) => {
            if(!!params.data.reportId){
              return { color: '#416AD3' };
            }
            return { color: '' };
          },
          onCellClicked: (event: CellClickedEvent) => {
            if(!!event.data.reportId){
              this.router.navigate(['reports', event.data.reportId]);
            }
          }
        },
        {
          headerName: 'Last Completed Step',
          headerTooltip: 'Last Completed Step',
          field: 'lastCompletedStepId',
          filter: 'agTextColumnFilter',
          filterValueGetter: (params: ValueGetterParams) => {
            const step = this.stepsMap?.get(params.data.lastCompletedStepId);
            return `${step?.orderNumber}. ${step?.name}`;
          },
          valueFormatter: (params: ValueFormatterParams) => {
            const step = this.stepsMap?.get(params.value);
            if(!step) return '';
            return `${step?.orderNumber}. ${step?.name}`;
          },
          width: 200,
          minWidth: 200,
          maxWidth: 200
        },
        {
          headerName: 'Error Notes',
          headerTooltip: 'Error Notes',
          field: 'errorNotes',
          tooltipField: 'errorNotes',
          filter: 'agTextColumnFilter',
          onCellClicked: (event: CellClickedEvent) => {
            this.dialogRef = this.dialog.open(ConfirmationDialogComponent, {
              data: {
                title: `Error Notes`,
                message: `<pre style="font-family: "League Spartan", sans-serif;">${event.data?.errorNotes}</pre>`,
                confirm: false,
                cancel: false
              }
            });
          },
          flex: 2
        },
        {
          headerName: 'Processing Time (mm:ss:ms) | (ms)',
          headerTooltip: 'Processing Time (mm:ss:ms) | (ms)',
          field: 'processingMilliseconds',
          align: 'right',
          filter: 'agNumberColumnFilter',
          valueFormatter: (params: ValueFormatterParams) => {
            if(!params.value) return '';
            const totalSeconds = Math.floor(params.value / 1000);
            const minutes = Math.floor(totalSeconds / 60).toFixed(0).padStart(2, '0');
            const seconds = (totalSeconds % 60).toFixed(0).padStart(2, '0');
            const millis = (params.value % 1000).toFixed(0).padStart(3, '0');
            return `${minutes}:${seconds}:${millis} | (${params.value})`;
          },
          flex: 2
        },
        {
          headerName: 'Processing Cost (USD)',
          headerTooltip: 'Processing Cost (USD)',
          field: 'processingCost',
          align: 'right',
          filter: 'agNumberColumnFilter',
          flex: 2
        }
      ],
      defaultColDef: { flex: 1, minWidth: 200, suppressMovable: this.isSmallScreen },
      getRowId: (params: GetRowIdParams): string => `${params.data.id}`,
      onGridReady: (params: GridReadyEvent) => { this.gridApi = params.api },
      rowSelection: "multiple",
      onSelectionChanged: (_) => this.anySelected = this.gridApi.getSelectedRows()?.length !== 0,
      tooltipShowDelay: 0,
      tooltipHideDelay: 3000,
      tooltipMouseTrack: true,
      context: {
        handleCheckboxChange: (node: RowNode, checkboxElement: HTMLInputElement): void => {
          const task = {...node.data} as Task;
          const isChecked = checkboxElement.checked;
          
          task.reviewed = isChecked;
    
          this.httpToggleReviewedSubscription = this.httpService.toggleReviewedTask(task.id).subscribe({
            next: (success: boolean) => {
              if(success){
                this.toastr.success(`Successfully marked task as ${isChecked ? 'reviewed' : 'unreviewed'}`, 'Success');
              }
              else {
                this.toastr.error(`Failed to mark task as ${isChecked ? 'reviewed' : 'unreviewed'} task`, 'Error');
                checkboxElement.checked = !isChecked;
                task.reviewed = !isChecked;
                node.setData(task);
              }
            },
            error: () => {
              this.toastr.error(`Failed to mark task as ${isChecked ? 'reviewed' : 'unreviewed'} task`, 'Error');
              checkboxElement.checked = !isChecked;
              task.reviewed = !isChecked;
              node.setData(task);
            }
          });
        }
      }
    } as GridOptions;
  }

  closeWS(): void {
    if(this.destroyLog$ && !this.destroyLog$.closed){
      this.destroyLog$.next();
      this.destroyLog$.complete();
    }

    if(this.socket$ && !this.socket$.closed){
      this.socket$.complete();
      this.socket$ = null;
    }

    if(this.wsLogsSubscription && !this.wsLogsSubscription.closed) this.wsLogsSubscription.unsubscribe();
    if(this.socketSubscription && !this.socketSubscription.closed) this.socketSubscription.unsubscribe();
  }

  ngOnDestroy(): void {
    this.closeWS();
    if(this.breakpointObserverSubscription) this.breakpointObserverSubscription.unsubscribe();
    if(this.httpBatchOverviewSubscription) this.httpBatchOverviewSubscription.unsubscribe();
    if(this.httpCancelBatchSubscription) this.httpCancelBatchSubscription.unsubscribe();
    if(this.httpCancelTasksSubscription) this.httpCancelTasksSubscription.unsubscribe();
    if(this.httpGetStepsSubscription) this.httpGetStepsSubscription.unsubscribe();
    if(this.httpToggleReviewedSubscription) this.httpToggleReviewedSubscription.unsubscribe();
  }

}
