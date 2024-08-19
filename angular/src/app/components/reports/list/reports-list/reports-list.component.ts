import { CommonModule } from '@angular/common';
import { Component } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatGridListModule } from '@angular/material/grid-list';
import { AgGridAngular } from 'ag-grid-angular';
import { ToolbarComponent } from '../../../partials/toolbar/toolbar.component';
import { MatPaginatorModule } from '@angular/material/paginator'; 
import { HttpService } from '../../../../services/http.service';
import { MatDialog, MatDialogRef } from '@angular/material/dialog';
import { finalize, Subscription } from 'rxjs';
import { GridApi, GridOptions, GetRowIdParams, GridReadyEvent, CellClickedEvent, IRowNode, FilterChangedEvent, FilterModel, SortChangedEvent, GridState, CellValueChangedEvent } from 'ag-grid-community';
import { ReportListResponse, Report, Parameter, Expression, MathData, AgSortModel, ReportListRequest, REPORT_STATUS } from '../../../../models';
import { Router } from '@angular/router';
import { ConfirmationDialogComponent } from '../../../dialogs/confirmation-dialog/confirmation-dialog.component';
import { ToastrService } from 'ngx-toastr';
import { ActionsCellComponent } from './actions-cell.component';
import { MatInputModule } from '@angular/material/input';
import { buildParameterColumns, buildExpressionColumns, booleanFilter, statusFilter } from './reports-list.util';
import { ManageFiltersDialogComponent } from '../manage-filters-dialog/manage-filters-dialog.component';
import { StatusCellComponent } from '../../../partials/report-status/status-cell.component';

@Component({
  selector: 'app-reports-list',
  standalone: true,
  imports: [ToolbarComponent, MatGridListModule, MatButtonModule, CommonModule,  AgGridAngular, MatPaginatorModule, MatInputModule],
  templateUrl: './reports-list.component.html',
  styleUrl: './reports-list.component.scss'
})
export class ReportsListComponent {

  public reports: Report[];
  public parameters: Parameter[];
  public expressions: Expression[];
  public mathDataLoaded: boolean = false;
  private dialogRef: MatDialogRef<any> = null;
  private gridApi: GridApi;
  public anySelected: boolean;

  public filterModels: FilterModel = null;
  public sortModels: AgSortModel[] = null;
  public pageIndex: number = 0;
  public pageSize: number = 50;
  public totalNumReports: number;

  public dirtyRowIds: Set<number> = new Set();
  public isGridDirty: boolean = false;

  private httpGetMathSubscription: Subscription;
  private httpGetReportListSubscription: Subscription;
  private httpDeleteReportSubscription: Subscription;
  private httpEvaluateSelectedReportsSubscription: Subscription;
  private httpEvaluateAllReportsSubscription: Subscription;
  private httpUploadReportSubscription: Subscription;
  private httpDownloadReportSubscription: Subscription;

  constructor(private httpService: HttpService, private router: Router, private dialog: MatDialog, private toastr: ToastrService){}

  ngOnInit(): void {
    this.getReports();
    this.httpGetMathSubscription = this.httpService.getMathData().subscribe((mathData: MathData) => {
      this.parameters = mathData.parameters;
      this.expressions = mathData.expressions;
      this.mathDataLoaded = true;
    });
  }

  getReports(){
    let oldReports: Report[] = [];
    this.gridApi?.forEachNode(node => oldReports.push(node.data as Report));
    this.gridApi?.setGridOption("loading", true);
    this.httpGetReportListSubscription = this.httpService.getReports(this.filterModels, this.sortModels, this.pageIndex, this.pageSize)
      .pipe(finalize(() => this.gridApi?.setGridOption("loading", false)))
      .subscribe((res: ReportListResponse) => {
        this.totalNumReports = res.totalNumReports;

        this.reports = [...res.reports];
        this.applyGridTransaction({remove: oldReports});
        this.applyGridTransaction({add: this.reports});
      });
  }

  public applyGridTransaction(transaction: any) {
    const result = this.gridApi?.applyTransaction(transaction) ?? null;
    if(result == null) return;
    
    result.add.forEach((row: any) => this.dirtyRowIds.delete(row.id));
    result.update.forEach((row: any) => this.dirtyRowIds.delete(row.id));
    result.remove.forEach((row: any) => this.dirtyRowIds.delete(row.id));
    
    this.isGridDirty = this.dirtyRowIds.size > 0;
  }

  setRowAsDirty(id: number){
    this.dirtyRowIds.add(id);
  }

  clearAllRowDirt(){
    this.dirtyRowIds.clear();
    this.isGridDirty = false;
  }

  paginate(event){
    this.pageIndex = event.pageIndex;
    this.getReports();
  }

  getGridOptions(): GridOptions {
    return {
      columnDefs: [
        {
          headerName: 'General Info',
          marryChildren: true,
          openByDefault: true,
          children: [
            {
              headerName: 'ID',
              field: 'id',
              headerCheckboxSelection: true,
              checkboxSelection: true,
              rowDrag: true,
              filter: 'agNumberColumnFilter',
              width: 200
            },
            {
              headerName: 'Name',
              field: 'name',
              filter: 'agTextColumnFilter',
              cellStyle: (_) => { return { color: '#416AD3' } },
              onCellClicked: (event: CellClickedEvent) => this.router.navigate(['/reports', event.data.id]),
              width: 400
            },
            { 
              headerName: 'Status',
              field: 'reportStatusId',
              cellRenderer: StatusCellComponent,
              width: 120,
              tooltipValueGetter: params => params.data.reportStatusId !== REPORT_STATUS.FAILURE ? params.data.reportStatus.description : params.data.notes,
              filter: 'agNumberColumnFilter', 
              filterParams: statusFilter
            },
            {
              headerName: 'Ignore',
              headerTooltip: 'Check this field to remove this report from future processing',
              field: `isIgnored`,
              editable: true,
              cellDataType: 'boolean',
              filter: 'agNumberColumnFilter', 
              filterParams: booleanFilter,
              width: 120
            }
          ]
        },
        {
          headerName: 'Parameters',
          marryChildren: true,
          openByDefault: true,
          children: buildParameterColumns(this.parameters)
        },
        {
          headerName: 'Expressions',
          marryChildren: true,
          openByDefault: true,
          children: buildExpressionColumns(this.expressions)
        },
        {
          headerName: 'Action',
          marryChildren: true,
          openByDefault: true,
          children: [
            { 
              cellRenderer: ActionsCellComponent,
              cellRendererParams: { "that": this },
              type: 'rightAligned',
              width: 225
            }
          ]
        }
      ],
      defaultColDef: { width: 225 },
      getRowId: (params: GetRowIdParams): string => `${params.data.id}`,
      onGridReady: (params: GridReadyEvent) => { this.gridApi = params.api },
      onSelectionChanged: (_) => this.anySelected = this.gridApi.getSelectedRows()?.length !== 0,
      rowDragManaged: true,
      rowDragMultiRow: true,
      rowSelection: "multiple",
      suppressRowClickSelection: true,
      singleClickEdit: true,
      tooltipShowDelay: 0,
      tooltipHideDelay: 3000,
      tooltipMouseTrack: true,
      onFilterChanged: (event: FilterChangedEvent) => {
        if(event.source === 'api') return;
        this.filterModels = this.gridApi.getFilterModel();
        this.getReports();
      },
      onSortChanged: (event: SortChangedEvent) => {
        if(event.source === 'api') return;
        const state: GridState = this.gridApi.getState();
        this.sortModels = state.sort?.sortModel ?? null;
        this.getReports();
      },
      onCellValueChanged: (event: CellValueChangedEvent) => {
        if(event.newValue === event.oldValue) return;

        const rowId = event.data.id; 
        if (rowId) {
          this.dirtyRowIds.add(rowId);
          this.isGridDirty = true;
        }
      }
    } as GridOptions;
  }

  openDeleteReportsConfirmationDialog(){
    if(!this.anySelected) return;

    let selected: Report[] = this.gridApi.getSelectedNodes().map((node: IRowNode) => node.data as Report);

    let html: string = selected.reduce((acc: string, r: Report) => {
        return acc +
          r.name ? `<li>` +
          (r.id && r.id > 0 ? `${r.id}` : '') +
          (r.id && r.id > 0 && r.name ? ` | ` : '') +
          (r.name ? `${r.name}` : '') +
          `</li>` : '';
    }, "");

    const theseItems = `these reports`;
    const thisItem = `this report`;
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
            this.deleteSelectedReports(selected);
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

  openReprocessReportsConfirmationDialog(existingReports: Report[], pdfs: File[]){
    let html: string = existingReports.reduce((acc: string, report: Report) => {
      return acc +
        `<li>` +
        (report ? `${report.name}` : '') +
        `</li>`;
    }, "");

    const message = `${existingReports.length > 1 ? `These reports` : `This report`} already exist in the database. Would you like to reprocess ${existingReports.length > 1 ? `them` : `it`} anyway?`;

    this.dialogRef = this.dialog.open(ConfirmationDialogComponent, {
      height: "60%",
      width: "40%",
      data: {
        title: `Reprocess?`,
        allowCloseWithoutAction: true,
        message: `${message} <ul>${html}</ul>`,
        confirm: {
          text: `Yes`,
          callback: () => {
            this.sendPDFs(pdfs);
            this.applyGridTransaction({remove: existingReports});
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

  private deleteSelectedReports(reportsToRemove: Array<Report>){
    this.httpDeleteReportSubscription = this.httpService.deleteReports(reportsToRemove).subscribe(() => {
        this.toastr.success(`${reportsToRemove.length} Report(s) deleted`, 'Success');
        const selectedReportIds = new Set<number>(reportsToRemove.map(report => report.id));
        this.reports = this.reports.filter(report => !selectedReportIds.has(report.id));
      });
  }

  checkRunExpressionType(){
    if(this.anySelected) this.evaluateSelected();
    else if(this.totalNumReports > 0) this.openRunExpressionsConfirmationDialog();
  }

  openRunExpressionsConfirmationDialog(){
    this.dialogRef = this.dialog.open(ConfirmationDialogComponent, {
      height: "60%",
      width: "40%",
      data: {
        title: `Run All Expressions?`,
        allowCloseWithoutAction: true,
        message: `You are about to reprocess the expressions for ${this.totalNumReports} report(s). This may take some time, but no additional cost. Are you sure you would like to continue?<br>Unsaved work on this page will not be computed. Please save first if you would like to see these values enter the calculations.`,
        confirm: {
          text: `Yes`,
          callback: () => {
            this.evaluateAll({
              filterModels: this.filterModels,
              sortModels: this.sortModels,
              limit: this.pageSize,
              offset: this.pageIndex
            } as ReportListRequest);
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

  evaluateSelected(){
    let selected: Report[] = this.gridApi.getSelectedNodes().map((node: IRowNode) => node.data as Report);
    this.httpEvaluateSelectedReportsSubscription = this.httpService.evaluateSelectedReports(selected).subscribe((reports: Report[]) => {
      this.substituteNewReports(reports);
    });
  }

  evaluateAll(reportListRequest: ReportListRequest){
    this.toastr.info('This may take some time.', 'Please wait');
    this.httpEvaluateAllReportsSubscription = this.httpService.evaluateAllReports(reportListRequest).subscribe(() => {});
  }

  save(){
    let all: Report[] = [];
    this.gridApi.forEachNode((node: IRowNode) => all.push(node.data as Report));
    this.httpEvaluateSelectedReportsSubscription = this.httpService.saveReports(all).subscribe((reports: Report[]) => {
      this.substituteNewReports(reports);
      this.clearAllRowDirt();
      this.toastr.success('Successfully saved report(s)', 'Success');
    });
  }

  private substituteNewReports(newReports: Report[]){
    let newReportMap: Map<number, Report> = new Map( newReports.map(r => [r.id, r]) );
    this.reports.forEach((oldReport, index) => {
      if(newReportMap.has(oldReport.id)){
        this.reports[index] = newReportMap.get(oldReport.id);
      }
    });
    
    this.applyGridTransaction({update: this.reports});
  }

  public uploadPDF(event: Event): void {
    const allowedFileTypes = ["application/pdf"];
    const inputElement = event.target as HTMLInputElement;

    if (inputElement.files && inputElement.files.length > 0) {
      let pdfs = [];
      for(let i = 0; i < inputElement.files.length; i++){
        const pdf = inputElement.files.item(i);
        if(!allowedFileTypes.includes(pdf.type)) continue;
        pdfs.push(pdf);
      }

      if(pdfs.length > 0){
        const pdfNames: string[] = pdfs.map(pdf => pdf.name);
        this.httpUploadReportSubscription = this.httpService.checkIfPDFExists(pdfNames).subscribe((reports: Report[]) => {
          const intersection = reports.filter(report => pdfNames.includes(report?.name));
          if(intersection.length > 0){
            this.openReprocessReportsConfirmationDialog(intersection, pdfs);
          }
          else {
            this.sendPDFs(pdfs);
          }
        });
      }
    }
  }

  public sendPDFs(pdfs: File[]){
    this.httpUploadReportSubscription = this.httpService.postPDFs(pdfs).subscribe(() => {});
    this.toastr.success(`Your PDF(s) have been sent to the backend. Please wait while they are being processed.`, 'Success');
  }

  public downloadPDF(params): void {
    this.httpDownloadReportSubscription = this.httpService.downloadReport(params?.data?.id).subscribe((blob) => {
      const a = document.createElement('a');
      const objectUrl = URL.createObjectURL(blob);
      a.href = objectUrl;
      a.download = params?.data?.name;
      a.click();
      URL.revokeObjectURL(objectUrl);
      this.toastr.success(`Your PDF has been downloaded.`, 'Success');
    });
  }

  openManageFiltersDialog() {
    this.dialogRef = this.dialog.open(ManageFiltersDialogComponent, {
      height: "60%",
      width: "40%",
      data: {
        that: this,
        request: {
          filterModels: this.filterModels,
          sortModels: this.sortModels
        } as ReportListRequest,
        parameters: this.parameters,
        expressions: this.expressions
      }
    });
  }

  ngDestroy(): void {
    if(this.httpGetMathSubscription) this.httpGetMathSubscription.unsubscribe();
    if(this.httpGetReportListSubscription) this.httpGetReportListSubscription.unsubscribe();
    if(this.httpDeleteReportSubscription) this.httpDeleteReportSubscription.unsubscribe();
    if(this.httpEvaluateSelectedReportsSubscription) this.httpEvaluateSelectedReportsSubscription.unsubscribe();
    if(this.httpEvaluateAllReportsSubscription) this.httpEvaluateAllReportsSubscription.unsubscribe();
    if(this.httpUploadReportSubscription) this.httpUploadReportSubscription.unsubscribe();
    if(this.httpDownloadReportSubscription) this.httpDownloadReportSubscription.unsubscribe();
  }

}
