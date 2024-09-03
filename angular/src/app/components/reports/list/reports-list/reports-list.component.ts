import { CommonModule } from '@angular/common';
import { Component, OnInit } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatGridListModule } from '@angular/material/grid-list';
import { AgGridAngular } from 'ag-grid-angular';
import { ToolbarComponent } from '../../../partials/toolbar/toolbar.component';
import { MatPaginatorModule } from '@angular/material/paginator'; 
import { HttpService } from '../../../../services/http.service';
import { MatDialog } from '@angular/material/dialog';
import { finalize, Subscription } from 'rxjs';
import { GridOptions, CellClickedEvent, IRowNode, FilterChangedEvent, FilterModel, SortChangedEvent, GridState, ApplyColumnStateParams } from 'ag-grid-community';
import { ReportListResponse, Report, Parameter, Expression, MathData, AgSortModel, ListQuery, REPORT_STATUS } from '../../../../models';
import { Router } from '@angular/router';
import { ConfirmationDialogComponent } from '../../../dialogs/confirmation-dialog/confirmation-dialog.component';
import { ToastrService } from 'ngx-toastr';
import { ActionsCellComponent } from './actions-cell.component';
import { MatInputModule } from '@angular/material/input';
import { buildParameterColumns, buildExpressionColumns, booleanFilter, statusFilter } from './reports-list.util';
import { ManageFiltersDialogComponent } from '../manage-filters-dialog/manage-filters-dialog.component';
import { StatusCellComponent } from '../../../partials/report-status/status-cell.component';
import { MatIconModule } from '@angular/material/icon';
import { MatTooltipModule } from '@angular/material/tooltip';
import { MatMenuModule } from '@angular/material/menu';
import { BaseEditableListComponent } from '../../../base/base-editable-list.component';
import { EditableListButtonsComponent } from '../../../base/editable-list-buttons/editable-list-buttons.component';
import { PromptSelectDialogComponent } from '../prompt-select-dialog/prompt-select-dialog.component';

@Component({
  selector: 'app-reports-list',
  standalone: true,
  templateUrl: './reports-list.component.html',
  imports: [CommonModule, AgGridAngular, ToolbarComponent, MatGridListModule, MatButtonModule, MatPaginatorModule, MatInputModule, MatIconModule, MatTooltipModule, MatMenuModule, EditableListButtonsComponent],
  styleUrl: './reports-list.component.scss'
})
export class ReportsListComponent extends BaseEditableListComponent<Report> implements OnInit {

  override itemNamePlural: string = 'reports';
  override itemNameSingular: string = 'report';
  override listData: Report[];
  override hasOrderNumber: boolean = false;

  override httpSave = this.httpService.saveReports.bind(this.httpService); 
  override httpDelete = this.httpService.deleteReports.bind(this.httpService);

  public parameters: Parameter[];
  public expressions: Expression[];
  public parametersLoaded: boolean = false;
  public expressionsLoaded: boolean = false;

  public filterModels: FilterModel = null;
  public sortModels: AgSortModel[] = null;
  public pageIndex: number = 0;
  public pageSize: number = 50;
  public totalNumReports: number;

  private httpGetParametersSubscription: Subscription;
  private httpGetExpressionsSubscription: Subscription;
  private httpGetReportListSubscription: Subscription;
  private httpEvaluateSelectedReportsSubscription: Subscription;
  private httpEvaluateAllReportsSubscription: Subscription;
  private httpUploadReportSubscription: Subscription;
  private httpDownloadReportSubscription: Subscription;

  constructor(private httpService: HttpService, private router: Router, toastr: ToastrService, dialog: MatDialog){
    super(toastr, dialog);
  }

  ngOnInit(): void {
    this.getReports();
    
    this.httpGetParametersSubscription = this.httpService.getParameters(true).subscribe((parameters: Parameter[]) => {
      this.parameters = parameters;
      this.parametersLoaded = true;
    });

    this.httpGetExpressionsSubscription = this.httpService.getExpressions(true).subscribe((expressions: Expression[]) => {
      this.expressions = expressions;
      this.expressionsLoaded = true;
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

        this.listData = [...res.reports];
        this.applyGridTransaction({remove: oldReports});
        this.applyGridTransaction({add: this.listData});
      });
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
              ...this.getDefaultIDColDef(),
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
          children: buildParameterColumns(this.parameters?.filter(p => p.deletedAt == null))
        },
        {
          headerName: 'Expressions',
          marryChildren: true,
          openByDefault: true,
          children: buildExpressionColumns(this.expressions?.filter(e => e.deletedAt == null))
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
      ...Object.assign({}, this.getDefaultGridParameters(), { defaultColDef: { width: 225 } }),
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
      }
    } as GridOptions;
  }

  openReprocessReportsConfirmationDialog(existingReports: Report[], pdfs: File[]){
    let html: string = existingReports.reduce((acc: string, report: Report) => {
      return acc +
        `<li>` +
        (report ? `<a href="/reports/${report.id}">${report.name}</a>` : '') +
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

  openRunExpressionsConfirmationDialog(): void {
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
            } as ListQuery);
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

  evaluateSelected(): void {
    let selected: Report[] = this.gridApi.getSelectedNodes().map((node: IRowNode) => node.data as Report);
    this.evaluateReprots(selected);
  }

  evaluateReprots(reports: Report[]): void {
    this.httpEvaluateSelectedReportsSubscription = this.httpService.evaluateSelectedReports(reports).subscribe((evaluated: Report[]) => {
      this.substituteNewReports(evaluated);
    });
  }

  evaluateAll(listQUery: ListQuery): void {
    this.toastr.info('This may take some time.', 'Please wait');
    this.httpEvaluateAllReportsSubscription = this.httpService.evaluateAllReports(listQUery).subscribe(() => {});
  }

  openPromptSelectDialog(): void {
    let selectedReports: Report[] = this.selectedListData.filter(r => r.reportStatusId !== REPORT_STATUS.PROCESSING) ?? [];

    this.dialogRef = this.dialog.open(PromptSelectDialogComponent, {
      height: "80%",
      width: "60%",
      data: {
        that: this,
        filterModels: this.filterModels,
        sortModels: this.sortModels,
        anySelected: !!selectedReports.length,
        parameters: this.parameters,
        listQuery: {
          filterModels: this.filterModels,
          sortModels: this.sortModels
        } as ListQuery,
        selectedReports
      }
    });
  }

  private substituteNewReports(newReports: Report[]): void {
    let newReportMap: Map<number, Report> = new Map( newReports.map(r => [r.id, r]) );
    this.listData.forEach((oldReport, index) => {
      if(newReportMap.has(oldReport.id)){
        this.listData[index] = newReportMap.get(oldReport.id);
      }
    });
    
    this.applyGridTransaction({update: this.listData});
  }

  public uploadPDF(event: Event): void {
    const allowedFileTypes = ["application/pdf"];
    const inputElement = event.target as HTMLInputElement;

    if (!inputElement.files || inputElement.files.length == 0) return;

    if (inputElement.files.length > 10) {
      this.toastr.warning('A maximum of 10 PDFs can be uploaded at a time');
      return;
    }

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

  public sendPDFs(pdfs: File[]): void {
    if(!pdfs || !pdfs.length) return;

    let lastName;
    for(let i = pdfs.length; i >= 0; --i){
      lastName = pdfs[i]?.name;
      if(lastName) break;
    }

    let anyErrors: boolean = false;
    for(const pdf of pdfs){
      setTimeout(() => {
        this.httpUploadReportSubscription = this.httpService.postPDF(pdf).subscribe((errorMessage) => {
          if(errorMessage){
            this.toastr.warning(errorMessage);
            anyErrors = true;
          } else if(!anyErrors && pdf.name === lastName){
            this.toastr.success(`Your Report(s) are being processed. You may periodically refresh to see their status.`);
          }
        });
      }, 10);
    }
  }

  openManageFiltersDialog(): void {
    this.dialogRef = this.dialog.open(ManageFiltersDialogComponent, {
      height: "60%",
      width: "40%",
      data: {
        that: this,
        request: {
          filterModels: this.filterModels,
          sortModels: this.sortModels
        } as ListQuery,
        parameters: this.parameters,
        expressions: this.expressions
      }
    });
  }

  clearFilters(){
    this.filterModels = null;
    this.sortModels = null;

    this.gridApi.setFilterModel(this.filterModels);

    this.gridApi.applyColumnState({
      state: this.sortModels,
      defaultState: { sort: null }
    } as ApplyColumnStateParams);

    this.getReports();
    this.dialogRef.close();
  }

  ngDestroy(): void {
    if(this.httpGetParametersSubscription) this.httpGetExpressionsSubscription.unsubscribe();
    if(this.httpGetExpressionsSubscription) this.httpGetExpressionsSubscription.unsubscribe();
    if(this.httpGetReportListSubscription) this.httpGetReportListSubscription.unsubscribe();
    if(this.httpEvaluateSelectedReportsSubscription) this.httpEvaluateSelectedReportsSubscription.unsubscribe();
    if(this.httpEvaluateAllReportsSubscription) this.httpEvaluateAllReportsSubscription.unsubscribe();
    if(this.httpUploadReportSubscription) this.httpUploadReportSubscription.unsubscribe();
    if(this.httpDownloadReportSubscription) this.httpDownloadReportSubscription.unsubscribe();
  }

}
