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
import { GridOptions, CellClickedEvent, FilterChangedEvent, FilterModel, SortChangedEvent, GridState, ApplyColumnStateParams, ColumnState, GridReadyEvent, SelectionChangedEvent } from 'ag-grid-community';
import { ListResponse, Report, Parameter, Expression, AgSortModel, ListQuery, UOM, SystemSettings, RunBatchRequest } from '../../../../models';
import { ActivatedRoute, Params, Router } from '@angular/router';
import { ConfirmationDialogComponent } from '../../../dialogs/confirmation-dialog/confirmation-dialog.component';
import { ToastrService } from 'ngx-toastr';
import { MatInputModule } from '@angular/material/input';
import { buildParameterColumns, buildExpressionColumns } from './reports-list.util';
import { BooleanFilter } from '../../../../utils/ag-grid-utils';
import { ManageFiltersDialogComponent } from '../manage-filters-dialog/manage-filters-dialog.component';
import { MatIconModule } from '@angular/material/icon';
import { MatTooltipModule } from '@angular/material/tooltip';
import { MatMenuModule } from '@angular/material/menu';
import { BaseEditableListComponent } from '../../../base/base-editable-list.component';
import { EditableListButtonsComponent } from '../../../base/editable-list-buttons/editable-list-buttons.component';
import { RunBatchDialogComponent } from '../run-batch-dialog/run-batch-dialog.component';
import { BreakpointObserver } from '@angular/cdk/layout';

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
  override hasUpdateable: boolean = false;
  override listData: Report[];

  override httpSave = this.httpService.saveReports.bind(this.httpService); 
  override httpDelete = this.httpService.deleteReports.bind(this.httpService);

  public parameters: Parameter[];
  public expressions: Expression[];
  public uomMap: Map<number, UOM>;
  public parametersLoaded: boolean = false;
  public expressionsLoaded: boolean = false;
  public uomsLoaded: boolean = false;

  public filterModels: FilterModel = null;
  public sortModels: AgSortModel[] = null;
  public pageIndex: number = 0;
  public pageSize: number = 50;
  public totalNumReports: number;

  public prevRequest: RunBatchRequest;
  public systemSettings: SystemSettings;

  private httpGetSystemSettingsSubscription: Subscription;
  private httpGetParametersSubscription: Subscription;
  private httpGetExpressionsSubscription: Subscription;
  private httpGetUOMsSubscription: Subscription;
  private httpGetReportListSubscription: Subscription;
  private httpEvaluateSelectedReportsSubscription: Subscription;
  private httpEvaluateAllReportsSubscription: Subscription;
  private httpUploadReportSubscription: Subscription;
  private httpDownloadReportSubscription: Subscription;
  private httpRescanDriveSubscription: Subscription;
  private queryParameterSubscription: Subscription;

  constructor(private httpService: HttpService, private router: Router, private route: ActivatedRoute, toastr: ToastrService, dialog: MatDialog, breakpointObserver: BreakpointObserver){
    super(toastr, dialog, breakpointObserver);
  }

  ngOnInit(): void {
    this.httpGetSystemSettingsSubscription = this.httpService.getSystemSettings().subscribe((systemSettings: SystemSettings) => {
      this.systemSettings = systemSettings;
    });

    this.getReports();
    
    this.httpGetParametersSubscription = this.httpService.getParameters().subscribe((parameters: Parameter[]) => {
      this.parameters = parameters;
      this.parametersLoaded = true;
    });

    this.httpGetExpressionsSubscription = this.httpService.getExpressions().subscribe((expressions: Expression[]) => {
      this.expressions = expressions;
      this.expressionsLoaded = true;
    });

    this.httpGetUOMsSubscription = this.httpService.getUOMs().subscribe((uoms: UOM[]) => {
      this.uomMap = new Map( uoms.map((uom: UOM) => [uom.id, uom]) );
      setTimeout(() => this.uomsLoaded = true);
    });

    this.queryParameterSubscription = this.route.queryParams.subscribe((params: Params) => {
      if (!this.prevRequest) {
        this.prevRequest = !!params?.['rjson'] ? JSON.parse(params['rjson']) : null;
        this.router.navigate([], {queryParams: {'rjson': null}, queryParamsHandling: 'merge'}); // clear query string once to avoid data leakage

        if (this.prevRequest) {
          this.filterModels = this.prevRequest.listQuery?.filterModels ?? null;
          this.sortModels = this.prevRequest.listQuery?.sortModels ?? null;
        }
      }
    });
  }

  getReports(){
    let oldReports: Report[] = [];
    this.gridApi?.forEachNode(node => oldReports.push(node.data as Report));
    this.gridApi?.setGridOption("loading", true);
    this.httpGetReportListSubscription = this.httpService.getReports(this.filterModels, this.sortModels, this.pageSize, (this.pageIndex * this.pageSize))
      .pipe(finalize(() => this.gridApi?.setGridOption("loading", false)))
      .subscribe((res: ListResponse<Report>) => {
        this.totalNumReports = res.totalRows;

        this.listData = [...res.listData];
        this.applyGridTransaction({remove: oldReports});
        this.applyGridTransaction({add: this.listData});

        if (this.prevRequest) this.openRunBatchDialog();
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
              pinned: params => this.isSmallScreen ? null : 'left',
              width: 150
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
              headerName: 'Ignore',
              headerTooltip: 'Check this field to remove this report from future processing',
              field: `isIgnored`,
              editable: true,
              cellDataType: 'boolean',
              filter: 'agNumberColumnFilter', 
              filterParams: BooleanFilter,
              width: 120
            },
            {
              headerName: 'Notes',
              field: 'notes',
              filter: 'agTextColumnFilter',
              cellDataType: 'text',
              editable: true,
              cellEditor: 'agLargeTextCellEditor',
              cellEditorPopup: true,
              width: 400
            }
          ]
        },
        {
          headerName: 'Parameters',
          marryChildren: true,
          openByDefault: true,
          children: buildParameterColumns(this.parameters, this.uomMap)
        },
        {
          headerName: 'Expressions',
          marryChildren: true,
          openByDefault: true,
          children: buildExpressionColumns(this.expressions, this.uomMap)
        }
      ],
      ...Object.assign({}, this.getDefaultGridParameters(), { defaultColDef: { width: 225, suppressMovable: this.isSmallScreen } }),
      onGridReady: (params: GridReadyEvent) => { 
        this.gridApi = params.api;
        this.applyFilters();
      },
      onSelectionChanged: (event: SelectionChangedEvent) => {
        super.onSelectionChanged(event);
        this.prevRequest = null;
      },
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

  openRunBatchDialog(): void {
    let selectedReports: Report[] = this.selectedListData ?? [];
    let selectedReportIds = selectedReports.map(sr => sr.id);
    let reportIds = !!this.prevRequest?.reportIds ? this.prevRequest.reportIds : selectedReportIds;

    this.dialogRef = this.dialog.open(RunBatchDialogComponent, {
      minHeight: (this.isSmallScreen ? "80%" : "50%"),
      minWidth: (this.isSmallScreen ? "100%" : "60%"),
      data: {
        that: this,
        numFiltered: this.totalNumReports,
        anyFiltered: !!this.totalNumReports,
        numSelected: reportIds.length,
        anySelected: !!reportIds.length,
        parameters: this.parameters,
        listQuery: {
          filterModels: this.filterModels,
          sortModels: this.sortModels
        } as ListQuery,
        selectedReportIds: reportIds,
        prevRequest: this.prevRequest
      }
    });
  }

  uploadPDF(event: Event): void {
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
          this.openReUploadConfirmationDialog(intersection, pdfs);
        }
        else {
          this.sendPDFs(pdfs);
        }
      });
    }
  }

  openReUploadConfirmationDialog(existingReports: Report[], pdfs: File[]){
    let html: string = existingReports.reduce((acc: string, report: Report) => {
      return acc +
        `<li>` +
        (report ? `<a href="/reports/${report.id}">${report.name}</a>` : '') +
        `</li>`;
    }, "");

    const message = `${existingReports.length > 1 ? `These reports` : `This report`} already exist in the database. Would you like to reupload ${existingReports.length > 1 ? `them` : `it`} anyway?`;

    this.dialogRef = this.dialog.open(ConfirmationDialogComponent, {
      data: {
        title: `Reupload?`,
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

  sendPDFs(pdfs: File[]): void {
    if(!pdfs || !pdfs.length) return;

    let lastName;
    for(let i = pdfs.length; i >= 0; --i){
      lastName = pdfs[i]?.name;
      if(lastName) break;
    }

    let anyErrors: boolean = false;
    for(const pdf of pdfs){
      this.httpUploadReportSubscription = this.httpService.postPDF(pdf).subscribe((errorMessage) => {
        if(errorMessage){
          this.toastr.warning(errorMessage);
          anyErrors = true;
        } else if(!anyErrors && pdf.name === lastName){
          this.toastr.success(`Your report${pdfs.length > 1 ? "s have been" : " was"} uploaded. You may run batches against ${pdfs.length > 1 ? "them" : "it"}.`);
        }
      });
    }
  }

  downloadPDFs(): void {
    if(!this.anySelected || this.selectedListData.length > 10) return;

    this.selectedListData.forEach((report: Report) => {
      this.httpDownloadReportSubscription = this.httpService.downloadReport(report.id).subscribe((blob) => {
        const a = document.createElement('a');
        const objectUrl = URL.createObjectURL(blob);
        a.href = objectUrl;
        a.download = report.name;
        a.click();
        URL.revokeObjectURL(objectUrl);
      });
    });
  }

  openDriveRescanConfirmationDialog(): void {
    this.dialogRef = this.dialog.open(ConfirmationDialogComponent, {
      data: {
        title: `rescan?`,
        message: `This will syncrhonize the filesystem with the database. This operation has the highest priority and may take resources away from any currently running batch operations. Are you sure you want to recan the drive?`,
        confirm: {
          text: `Yes`,
          callback: () => {
            this.httpRescanDriveSubscription = this.httpService.rescanDrive().subscribe(() => {
              this.toastr.success(`Rescanning of the drive has been initiated`);
            });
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

  openManageFiltersDialog(): void {
    this.dialogRef = this.dialog.open(ManageFiltersDialogComponent, {
      height: "500px",
      width: "500px",
      minHeight: "60%",
      minWidth: "40%",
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
    this.applyFilters();
    this.getReports();
    this.dialogRef.close();
  }

  applyFilters(){
    this.gridApi.setFilterModel(this.filterModels);

    this.gridApi.applyColumnState({
      state: this.sortModels,
      defaultState: { sort: null }
    } as ApplyColumnStateParams);
  }

  override ngOnDestroy(): void {
    super.ngOnDestroy();
    if(this.httpGetSystemSettingsSubscription) this.httpGetSystemSettingsSubscription.unsubscribe();
    if(this.httpGetParametersSubscription) this.httpGetParametersSubscription.unsubscribe();
    if(this.httpGetExpressionsSubscription) this.httpGetExpressionsSubscription.unsubscribe();
    if(this.httpGetUOMsSubscription) this.httpGetUOMsSubscription.unsubscribe();
    if(this.httpGetReportListSubscription) this.httpGetReportListSubscription.unsubscribe();
    if(this.httpEvaluateSelectedReportsSubscription) this.httpEvaluateSelectedReportsSubscription.unsubscribe();
    if(this.httpEvaluateAllReportsSubscription) this.httpEvaluateAllReportsSubscription.unsubscribe();
    if(this.httpUploadReportSubscription) this.httpUploadReportSubscription.unsubscribe();
    if(this.httpDownloadReportSubscription) this.httpDownloadReportSubscription.unsubscribe();
    if(this.httpRescanDriveSubscription) this.httpRescanDriveSubscription.unsubscribe();
    if(this.queryParameterSubscription) this.queryParameterSubscription.unsubscribe();
  }

}
