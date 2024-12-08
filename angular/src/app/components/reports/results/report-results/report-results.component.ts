import { ChangeDetectorRef, Component } from '@angular/core';
import { ToolbarComponent } from '../../../partials/toolbar/toolbar.component';
import { MatGridListModule } from '@angular/material/grid-list';
import { ActivatedRoute } from '@angular/router';
import { HttpService } from '../../../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { Subscription } from 'rxjs';
import { Answer, Block, Constant, Evaluation, Expression, Parameter, Prompt, Report, ReportParameter, Similarity, UOM } from "../../../../models";
import { AgGridAngular } from 'ag-grid-angular';
import { GridOptions, GetRowIdParams, CellClickedEvent, ValueFormatterParams, ValueGetterParams } from 'ag-grid-community';
import { CommonModule } from '@angular/common';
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

@Component({
  selector: 'app-report-results',
  standalone: true,
  imports: [ToolbarComponent, MatGridListModule, AgGridAngular, CommonModule, MatIconModule, MatButtonModule, MatTabsModule, MatTooltipModule, ReportParameterEditComponent, AnswerEditComponent, EvaluationsTableComponent],
  templateUrl: './report-results.component.html',
  styleUrl: './report-results.component.scss'
})
export class ReportResultsComponent {

  prompts: Prompt[];

  report: Report;
  blocks: Block[];
  similarities: Map<number, Similarity[]>;
  answers: Map<number, Answer>;
  reportParameters: Map<number, ReportParameter>;
  evaluations: Map<number, Evaluation>;

  parameters: Parameter[];
  parametersMap: Map<number, Parameter[]>;

  expressions: Expression[];
  expressionsMap: Map<number, Expression>;

  variables: Map<string, number> = new Map();
  variablesLoaded: number = 0;
  variablesExpected: number = 3;
  uomMap: Map<number, UOM>;

  answersLoaded: boolean = false;
  reportParametersLoaded: boolean = false;
  uomsLoaded: boolean = false;

  isSmallScreen: boolean;

  private dialogRef: MatDialogRef<any> = null;

  private getBlocksSubscription: Subscription;
  private getReportByIdSubscription: Subscription;
  private getSimilaritiesSubscription: Subscription;
  private getAnswersSubscription: Subscription;
  private getReportParametersSubscription: Subscription;
  private getEvaluationsSubscription: Subscription;
  private getPromptsSubscription: Subscription;
  private getParametersSubscription: Subscription;
  private getConstantSubscription: Subscription;
  private getExpressionSubscription: Subscription;
  private getUOMSubscription: Subscription;
  private deletePromptOutputsByReportSubscription: Subscription;
  private breakpointObserverSubscription: Subscription;

  constructor(private route: ActivatedRoute, private httpService: HttpService, private toastr: ToastrService, private dialog: MatDialog, private breakpointObserver: BreakpointObserver, private cdr: ChangeDetectorRef){}

  ngOnInit(): void {
    const id: number = Number(this.route.snapshot.params['id']);

    this.getReportByIdSubscription = this.httpService.getReportById(id).subscribe((report: Report) => {
      this.report = report;
    });

    this.getSimilaritiesSubscription = this.httpService.getSimilaritiesByReportId(id).subscribe((similarities: Similarity[]) => {
      this.similarities = new Map(
        similarities?.reduce((acc, similarity) => {
          acc.set(similarity.promptId, [...(acc.get(similarity.promptId) || []), similarity]);
          return acc;
        }, new Map<number, Similarity[]>())
      );
    });

    this.getAnswersSubscription = this.httpService.getAnswersByReportId(id).subscribe((answers: Answer[]) => {
      this.answers = new Map( answers?.map(a => [a.promptId, a]) );
      setTimeout(() => this.answersLoaded = true);
    });

    this.getReportParametersSubscription = this.httpService.getReportParametersByReportId(id).subscribe((reportParameters: ReportParameter[]) => {
      this.reportParameters = new Map( reportParameters?.map(rp => [rp.parameterId, rp]) );
      setTimeout(() => this.onParametersAndReportParametersLoaded());
      setTimeout(() => this.reportParametersLoaded = true);
    });

    this.getEvaluationsSubscription = this.httpService.getEvaluationByReportId(id).subscribe((evaluations: Evaluation[]) => {
      this.evaluations = new Map( evaluations?.map(e => [e.expressionId, e]) );
      setTimeout(() => this.onExpressionsAndEvaluationsLoaded());
    });

    this.getParametersSubscription = this.httpService.getParameters().subscribe((parameters: Parameter[]) => {
      this.parameters = parameters ?? [];
      this.onParametersAndReportParametersLoaded();

      this.parametersMap = new Map(
        parameters?.reduce((acc, parameter) => {
          acc.set(parameter.promptId, [...(acc.get(parameter.promptId) || []), parameter]);
          return acc;
        }, new Map<number, Parameter[]>())
      );
    });

    this.getConstantSubscription = this.httpService.getConstants().subscribe((constants: Constant[]) => {
      constants.forEach(c => this.variables.set(c.variableName, c.value));
      this.incrementVariablesLoaded();
    });

    this.getExpressionSubscription = this.httpService.getExpressions().subscribe((expressions: Expression[]) => {
      this.expressions = expressions;
      this.onExpressionsAndEvaluationsLoaded();
      this.expressionsMap = new Map( expressions.map(e => [e.id, e]) );
    });

    this.getPromptsSubscription = this.httpService.getPromptList().subscribe((prompts: Prompt[]) => {
      this.prompts = prompts;
    });

    this.getUOMSubscription = this.httpService.getUOMs().subscribe((uoms: UOM[]) => {
      this.uomMap = new Map( uoms.map((uom: UOM) => [uom.id, uom]) );
      setTimeout(() => this.uomsLoaded = true);
    });

    this.breakpointObserverSubscription = this.breakpointObserver.observe([Breakpoints.XSmall, Breakpoints.Small, Breakpoints.Handset]).subscribe((result: BreakpointState) => {
      this.isSmallScreen = result.matches;
    });
  }

  onParametersAndReportParametersLoaded(): void {
    const reportParameters: Map<number, ReportParameter> = this.reportParameters ?? new Map();
    const parameters: Parameter[] = this.parameters ?? [];
    if(reportParameters.size == 0 || parameters.length == 0) return;
    for(let p of parameters){
      this.variables.set(p.variableName, reportParameters.get(p.id)?.numberValue);
    }
    this.incrementVariablesLoaded();
  }

  onExpressionsAndEvaluationsLoaded(): void {
    const evaluations: Map<number, Evaluation> = this.evaluations ?? new Map();
    const expressions: Map<number, Expression> = this.expressionsMap ?? new Map();
    if(evaluations.size == 0 || expressions.size == 0) return;
    for(let expressionId of expressions.keys()){
      this.variables.set(expressions.get(expressionId)?.variableName, evaluations.get(expressionId)?.value);
    }
    this.incrementVariablesLoaded();
  }

  incrementVariablesLoaded(): void {
    setTimeout(() => {
      this.variablesLoaded++;
      this.cdr.detectChanges();
    });
  }

  onTabChange(event: MatTabChangeEvent): void {
    if (event.index === 1 && !this.blocks) {
      this.loadBlocks();
    }
  }

  loadBlocks(): void {
    this.getBlocksSubscription = this.httpService.getBlocksByReportId(this.report.id).subscribe((blocks: Block[]) => {
      this.blocks = blocks;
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
                title: `Page: ${event.data.block?.pageNumber} | Relatedness: ${Math.round((event.data.relatedness ?? 0) * 100)}%`,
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
          valueFormatter: (params) => Math.round(params.value * 100),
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
                title: `Page: ${event.data.pageNumber}`,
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
                if(this.parametersMap?.get(promptId)?.length > 0) {
                  for(let parameter of this.parametersMap?.get(promptId)) {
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

  ngDestroy(): void {
    if(this.getBlocksSubscription) this.getBlocksSubscription.unsubscribe();
    if(this.getReportByIdSubscription) this.getReportByIdSubscription.unsubscribe();
    if(this.getSimilaritiesSubscription) this.getSimilaritiesSubscription.unsubscribe();
    if(this.getAnswersSubscription) this.getAnswersSubscription.unsubscribe();
    if(this.getReportParametersSubscription) this.getReportParametersSubscription.unsubscribe();
    if(this.getEvaluationsSubscription) this.getEvaluationsSubscription.unsubscribe();
    if(this.getParametersSubscription) this.getParametersSubscription.unsubscribe();
    if(this.getPromptsSubscription) this.getPromptsSubscription.unsubscribe();
    if(this.getConstantSubscription) this.getConstantSubscription.unsubscribe();
    if(this.getExpressionSubscription) this.getExpressionSubscription.unsubscribe();
    if(this.getUOMSubscription) this.getUOMSubscription.unsubscribe();
    if(this.deletePromptOutputsByReportSubscription) this.deletePromptOutputsByReportSubscription.unsubscribe();
    if(this.breakpointObserverSubscription) this.breakpointObserverSubscription.unsubscribe();
  }

}
