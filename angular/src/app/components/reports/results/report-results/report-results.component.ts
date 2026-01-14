import { Component } from '@angular/core';
import { ToolbarComponent } from '../../../partials/toolbar/toolbar.component';
import { MatGridListModule } from '@angular/material/grid-list';
import { ActivatedRoute } from '@angular/router';
import { HttpService } from '../../../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { finalize, forkJoin, Observable, of, shareReplay, Subscription, tap } from 'rxjs';
import { Answer, Block, DataType, Evaluation, Expression, Parameter, Prompt, PromptGroup, Report, ReportParameter, Similarity, UOM } from "../../../../models";
import { AgGridAngular } from 'ag-grid-angular';
import { GridOptions, GetRowIdParams, CellClickedEvent, ValueFormatterParams, ValueGetterParams } from 'ag-grid-community';

import { MatIconModule } from '@angular/material/icon';
import { MatButtonModule } from '@angular/material/button';
import { MatDialog, MatDialogRef } from '@angular/material/dialog';
import { ConfirmationDialogComponent } from '../../../dialogs/confirmation-dialog/confirmation-dialog.component';
import { ReportParameterEditComponent } from '../report-parameter-edit/report-parameter-edit.component';
import { AnswerEditComponent } from '../answer-edit/answer-edit.component';
import {MatTabChangeEvent, MatTabsModule} from '@angular/material/tabs';
import { MatTooltipModule } from '@angular/material/tooltip';
import { BreakpointObserver, Breakpoints, BreakpointState } from '@angular/cdk/layout';
import { EvaluationsTableComponent } from "../evaluations-table/evaluations-table.component";
import { MatExpansionModule } from '@angular/material/expansion';
import { MatDividerModule } from '@angular/material/divider';
import { MatChipListboxChange, MatChipsModule } from '@angular/material/chips';
import { MatProgressSpinnerModule } from '@angular/material/progress-spinner';
import { ModelUtil } from '../../../../utils/model-util';

enum TABS {
  PARAMETERS_AND_ANSWERS = 0,
  EVALUATED_EXPRESSIONS = 1,
  BLOCKS = 2
}

@Component({
    selector: 'app-report-results',
    imports: [ToolbarComponent, MatGridListModule, AgGridAngular, MatIconModule, MatButtonModule, MatTabsModule, MatTooltipModule, MatExpansionModule, MatDividerModule, MatChipsModule, MatProgressSpinnerModule, ReportParameterEditComponent, AnswerEditComponent, EvaluationsTableComponent],
    templateUrl: './report-results.component.html',
    styleUrl: './report-results.component.scss'
})
export class ReportResultsComponent {

  promptGroups: PromptGroup[];
  selectedPromptGroupId: number;

  prompts: Map<number, Prompt[]> = new Map();
  loadingPrompts: Map<number, boolean> = new Map<number, boolean>();

  report: Report;
  blocks: Block[];

  similarities: Map<number, Similarity[]>;
  loadingSimilarities: Map<number, boolean> = new Map<number, boolean>();

  answers: Map<number, Answer>;
  answersLoaded: Map<number, boolean> = new Map();
  
  reportParameters: Map<number, ReportParameter>;
  parameters: Map<number, Parameter[]> = new Map();
  parametersLoaded: Map<number, boolean> = new Map<number, boolean>();
  loadedParameterIds: Map<number, Set<number>> = new Map<number, Set<number>>;

  expressions: Expression[];
  evaluations: Map<number, Evaluation>;

  variables: Map<string, any> = new Map();
  allVariablesLoaded: boolean = false;

  uomMap: Map<number, UOM>;
  uomsLoaded: boolean = false;

  dataTypes: DataType[];
  dataTypeMap: Map<number, string>;
  dataTypeMapBuilt: boolean = false;

  isSmallScreen: boolean;

  private dialogRef: MatDialogRef<any> = null;

  private getPromptGroupsSubscription: Subscription;
  private getPromptsSubscription: Subscription;
  private getReportByIdSubscription: Subscription;
  private getBlocksSubscription: Subscription;
  private getSimilaritiesSubscription: Subscription;
  private getAnswersSubscription: Subscription;
  private getUOMSubscription: Subscription;
  private httpGetDataTypesSubscription: Subscription;
  private deletePromptOutputsByReportSubscription: Subscription;
  private breakpointObserverSubscription: Subscription;

  private parametersAndReportParametersSubscription: Subscription;
  private expressionsAndEvaluationsSubscription: Subscription;
  private allVariablessSubscription: Subscription;

  constructor(private route: ActivatedRoute, private httpService: HttpService, private toastr: ToastrService, private dialog: MatDialog, private breakpointObserver: BreakpointObserver){}

  ngOnInit(): void {
    const id: number = Number(this.route.snapshot.params['id']);

    this.getPromptGroupsSubscription = this.httpService.getPromptGroups().subscribe((promptGroups: PromptGroup[]) => {
      this.promptGroups = promptGroups;
    });

    this.getReportByIdSubscription = this.httpService.getReportById(id).subscribe((report: Report) => {
      this.report = report;
    });

    this.getUOMSubscription = this.httpService.getUOMs().subscribe((uoms: UOM[]) => {
      this.uomMap = new Map( uoms.map((uom: UOM) => [uom.id, uom]) );
      setTimeout(() => this.uomsLoaded = true);
    });

    this.httpGetDataTypesSubscription = this.httpService.getDataTypes().subscribe((dataTypes: DataType[]) => {
      this.dataTypes = dataTypes ?? [];
      this.dataTypeMap = new Map( this.dataTypes.map(c => [c.id, c.name ?? '']) );
      setTimeout(() => this.dataTypeMapBuilt = true);
    });

    this.breakpointObserverSubscription = this.breakpointObserver.observe([Breakpoints.XSmall, Breakpoints.Small, Breakpoints.Handset]).subscribe((result: BreakpointState) => {
      this.isSmallScreen = result.matches;
    });
  }

  tabChangeTimeout: any;
  onTabChange(event: MatTabChangeEvent): void {
    clearTimeout(this.tabChangeTimeout);
    this.tabChangeTimeout = setTimeout(() => {
      if (event.index === TABS.EVALUATED_EXPRESSIONS && !this.allVariablessSubscription) {
        this.getAllMathVariables();
      } else if (event.index === TABS.BLOCKS && !this.blocks) {
        this.getBlocks();
      }
    }, 100);
  }

  getAllMathVariables(): void {
    if(!this.report?.id) return;

    const [parametersCall, reportParametersCall] = this.loadParameters();
    const expressionsCall = this.httpService.getExpressions();
    const evaluationsCall = this.httpService.getEvaluationByReportId(this.report.id);
    const constantsCall = this.httpService.getConstants();;

    this.allVariablessSubscription = forkJoin([reportParametersCall, parametersCall, expressionsCall, evaluationsCall, constantsCall])
      .pipe(finalize(() => this.allVariablesLoaded = true))
      .subscribe({
        next: ([reportParameters, parameters, expressions, evaluations, constants]) => {
          this.expressions = expressions.sort((a: Expression, b: Expression) => a.orderNumber - b.orderNumber);
          this.evaluations = new Map(evaluations?.map(e => [e.expressionId, e]));
          
          const evaluationsMap: Map<number, Evaluation> = this.evaluations ?? new Map();
          const expressionsMap: Map<number, Expression> = new Map(this.expressions.map(e => [e.id, e]));
          
          if (evaluationsMap.size > 0 && expressionsMap.size > 0) {
            for (let expressionId of expressionsMap.keys()) {
              this.variables.set(
                expressionsMap.get(expressionId)?.variableName, 
                ModelUtil.formatValueFromDataType(evaluationsMap.get(expressionId))
              );
            }
          }

          constants.forEach(c => this.variables.set(c.variableName, c.value));
        },
        error: (err) => console.error(err),
      });
  }

  getGridOptions(): GridOptions {
    return {
      columnDefs: [
        {
          headerName: 'Page Number',
          field: 'block.pageNumber',
          filter: 'agNumberColumnFilter',
          minWidth: 75
        },
        {
          headerName: 'Text',
          field: 'block.text',
          filter: 'agTextColumnFilter',
          flex: 5,
          onCellClicked: (event: CellClickedEvent) => {
            this.dialogRef = this.dialog.open(ConfirmationDialogComponent, {
              data: {
                title: (event.data.block?.pageNumber ? `Page: ${event.data.block?.pageNumber} | ` : '') + `Relatedness: ${Math.round((event.data.relatedness ?? 0) * 100)}%`,
                message: event.data.block?.text,
                confirm: false,
                cancel: false
              }
            });
          }
        },
        {
          headerName: 'Relatedness (%)',
          field: 'relatedness',
          filter: 'agNumberColumnFilter',
          valueFormatter: (params) => params.value !== undefined ? Math.round(params.value * 100) : "",
          minWidth: 75
        },
      ],
      defaultColDef: { flex: 1, suppressMovable: this.isSmallScreen },
      getRowId: (params: GetRowIdParams): string => `${params.data.id}`,
      singleClickEdit: true
    } as GridOptions;
  }

  getBlockListGridOptions(): GridOptions {
    return {
      columnDefs: [
        {
          headerName: 'Page Number',
          field: 'pageNumber',
          filter: 'agNumberColumnFilter',
          minWidth: 75
        },
        {
          headerName: 'Text',
          field: 'text',
          filter: 'agTextColumnFilter',
          flex: 5,
          onCellClicked: (event: CellClickedEvent) => {
            this.dialogRef = this.dialog.open(ConfirmationDialogComponent, {
              data: {
                title: event.data.pageNumber ? `Page: ${event.data.pageNumber}` : '',
                message: event.data.text,
                confirm: false,
                cancel: false
              }
            });
          }
        },
        {
          headerName: 'Has Embedding',
          filter: 'agStringColumnFilter',
          minWidth: 75,
          valueGetter: (params: ValueGetterParams) => {
            return params.data.hasEmbedding;
          },
          valueFormatter: (params: ValueFormatterParams) => {
            if(params.value === null || params.value === undefined) return '';
            return params.value ? 'Yes' : 'No'
          },
          filterValueGetter: (params: ValueGetterParams) => {
            if(params.data.hasEmbedding === null || params.data.hasEmbedding === undefined) return '';
            return params.data.hasEmbedding ? 'Yes' : 'No'
          }
        }
      ],
      defaultColDef: { flex: 1, suppressMovable: this.isSmallScreen },
      getRowId: (params: GetRowIdParams): string => `${params.data.id}`,
      singleClickEdit: true
    } as GridOptions;
  }

  openDeleteResultsConfirmationDialog(promptId: number){
    this.dialogRef = this.dialog.open(ConfirmationDialogComponent, {
      data: {
        title: `Delete?`,
        message: `Are you sure you would like to delete these outputs?`,
        confirm: {
          text: `Confirm`,
          callback: () => {
            this.deletePromptOutputsByReportSubscription = this.httpService.deletePromptOutputsByReport(this.report.id, promptId).subscribe((success: boolean) => {
              if(success){
                this.similarities.delete(promptId);
                this.answers.delete(promptId);
                if(this.parameters?.get(promptId)?.length > 0) {
                  for(let parameter of this.parameters?.get(promptId)) {
                    this.reportParameters.delete(parameter.id);
                  }
                }
                
                this.toastr.success(`Successfully deleted prompt outputs for report ${this.report.name}.`);
              }
              else {
                this.toastr.error(`Failed to delete prompt outputs for report ${this.report.name}.`);
              }
              this.dialogRef.close();
            });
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

  private getBlocks(): void {
    if(!this.report?.id) return;

    this.getBlocksSubscription = this.httpService.getBlocksByReportId(this.report.id).subscribe((blocks: Block[]) => {
      this.blocks = blocks;
    });
  }

  private getSimilarites(promptId: number): void {
    if(!this.report?.id) return;

    if(!this.similarities) this.similarities = new Map<number, Similarity[]>();

    if(this.similarities.has(promptId)) return;

    this.loadingSimilarities.set(promptId, true);
    this.getSimilaritiesSubscription = this.httpService.getSimilaritiesByReportId(promptId, this.report.id)
      .pipe(finalize(() => this.loadingSimilarities.set(promptId, false)))
      .subscribe((similarities: Similarity[]) => {
        this.similarities.set(promptId, similarities ?? []);
      });
  }

  private getPrompts(promptGroupId: number = null): void {
    if(this.prompts.has(promptGroupId)) return;

    let method: (...any) => Observable<Prompt[]>;
    let args: any[];
    if(promptGroupId === null){
      method = this.httpService.getPrompts;
      args = [];
    } else {
      method = this.httpService.getPrompts;
      args = [promptGroupId];
    }

    if(!this.prompts) this.prompts = new Map<number, Prompt[]>();

    this.loadingPrompts.set(promptGroupId, true);
    this.getPromptsSubscription = method.apply(this.httpService, args)
      .pipe(finalize(() => this.loadingPrompts.set(promptGroupId, false)))
      .subscribe((prompts: Prompt[]) => {
        this.prompts.set(promptGroupId, prompts ?? []);
      });
  }

  private getAnswers(promptGroupId: number = null): void {
    if(!this.report?.id) return;

    if(this.answersLoaded.get(promptGroupId) === true) return;

    let method: (...any) => Observable<Answer[]>;
    let args: any[];
    if(promptGroupId === null){
      method = this.httpService.getAnswersByReportId;
      args = [this.report.id];
    } else {
      method = this.httpService.getAnswerByPromptGroupAndReportId;
      args = [promptGroupId, this.report.id];
    }

    if(!this.answers) this.answers = new Map();

    this.answersLoaded.set(promptGroupId, false);
    this.getAnswersSubscription = method.apply(this.httpService, args)
      .pipe(finalize(() => this.answersLoaded.set(promptGroupId, true)))
      .subscribe((answers: Answer[]) => {
        answers.forEach(a => this.answers.set(a.promptId, a));
      });
  }

  private loadParameters(promptGroupId: number = null): [Observable<Parameter[]>, Observable<ReportParameter[]>] {
    const parametersCall = this.getParameters(promptGroupId);
    const reportParametersCall = this.getReportParameters(promptGroupId);
    this.subscribeToParameters(parametersCall, reportParametersCall, promptGroupId);
    return [parametersCall, reportParametersCall];
  }

  private getParameters(promptGroupId: number = null): Observable<Parameter[]> {
    if(this.parametersLoaded.get(promptGroupId) === true) return of([]);

    if(!this.parameters) this.parameters = new Map();

    return this.httpService.getParameters(promptGroupId)
      .pipe(
        tap((parameters: Parameter[]) => {
          parameters.forEach((parameter: Parameter) => {
            if(!this.parameters.has(parameter.promptId)) this.parameters.set(parameter.promptId, []);
            if(!this.loadedParameterIds.has(parameter.promptId)) this.loadedParameterIds.set(parameter.promptId, new Set());
            
            if(!this.loadedParameterIds.get(parameter.promptId).has(parameter.id)){
              this.parameters.get(parameter.promptId).push(parameter);
              this.loadedParameterIds.get(parameter.promptId).add(parameter.id);
            }
          });
        }),
        shareReplay(1) // avoid multiple calls to backend
      );
  }

  private getReportParameters(promptGroupId: number = null): Observable<ReportParameter[]> {
    if(!this.report?.id) return of([]);

    if(this.parametersLoaded.get(promptGroupId) === true) return of([]);

    let method: (...any) => Observable<ReportParameter[]>;
    let args: any[];
    if(promptGroupId === null){
      method = this.httpService.getReportParametersByReportId;
      args = [this.report.id];
    } else {
      method = this.httpService.getReportParametersByPromptGroupAndReportId;
      args = [promptGroupId, this.report.id];
    }

    if(!this.reportParameters) this.reportParameters = new Map();

    return method.apply(this.httpService, args)
      .pipe(
        tap((reportParameters: ReportParameter[]) => {
          reportParameters.forEach(rp => this.reportParameters.set(rp.parameterId, rp));
        }),
        shareReplay(1) // avoid multiple calls to backend
      );
  }

  private subscribeToParameters(parametersCall: Observable<Parameter[]>, reportParametersCall: Observable<ReportParameter[]>, promptGroupId: number = null): void {
    this.parametersLoaded.set(promptGroupId, false);

    this.parametersAndReportParametersSubscription = forkJoin([parametersCall, reportParametersCall])
      .pipe(finalize(() => this.parametersLoaded.set(promptGroupId, true)))
      .subscribe({
        next: ([params, reportParams]) => {
          const parameters: Parameter[] = [];
          this.parameters.forEach((values: Parameter[]) => parameters.push(...values));

          const reportParameters: Map<number, ReportParameter> = this.reportParameters ?? new Map();

          if(parameters.length == 0 || reportParameters.size == 0) return;

          for(let p of parameters){
            this.variables.set(p.variableName, ModelUtil.formatValueFromDataType(reportParameters.get(p.id), p.dataTypeId));
          }
        },
        error: (err) => console.error(err),
      });
  }

  shouldShowFoundParameters(promptGroupId: number, promptId: number): boolean {
    return this.uomsLoaded
        && this.parametersLoaded.get(promptGroupId)
        && this.parameters?.get(promptId)?.length > 0;
  }

  onChipSelectionChange(event: MatChipListboxChange): void {
    this.selectedPromptGroupId = event.value;

    if(event.value === undefined) return;

    this.getPrompts(event.value);
    this.getAnswers(event.value);

    this.loadParameters(event.value);
  }

  onSimilaritiesExpansionPanelOpened(promptId: number): void {
    this.getSimilarites(promptId);
  }

  ngDestroy(): void {
    if(this.getBlocksSubscription) this.getBlocksSubscription.unsubscribe();
    if(this.getReportByIdSubscription) this.getReportByIdSubscription.unsubscribe();
    if(this.getSimilaritiesSubscription) this.getSimilaritiesSubscription.unsubscribe();
    if(this.getAnswersSubscription) this.getAnswersSubscription.unsubscribe();
    if(this.getPromptGroupsSubscription) this.getPromptGroupsSubscription.unsubscribe();
    if(this.getPromptsSubscription) this.getPromptsSubscription.unsubscribe();
    if(this.getUOMSubscription) this.getUOMSubscription.unsubscribe();
    if(this.httpGetDataTypesSubscription) this.httpGetDataTypesSubscription.unsubscribe();
    if(this.deletePromptOutputsByReportSubscription) this.deletePromptOutputsByReportSubscription.unsubscribe();
    if(this.breakpointObserverSubscription) this.breakpointObserverSubscription.unsubscribe();

    if(this.parametersAndReportParametersSubscription) this.parametersAndReportParametersSubscription.unsubscribe();
    if(this.expressionsAndEvaluationsSubscription) this.expressionsAndEvaluationsSubscription.unsubscribe();
    if(this.allVariablessSubscription) this.allVariablessSubscription.unsubscribe();
  }

}
