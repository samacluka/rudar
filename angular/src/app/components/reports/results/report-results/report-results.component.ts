import { Component } from '@angular/core';
import { ToolbarComponent } from '../../../partials/toolbar/toolbar.component';
import { MatGridListModule } from '@angular/material/grid-list';
import { ActivatedRoute } from '@angular/router';
import { HttpService } from '../../../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { Subscription } from 'rxjs';
import { Answer, Parameter, Prompt, Report, Similarity, UOM } from "../../../../models";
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
import { Block } from '@angular/compiler';
import { MatTooltipModule } from '@angular/material/tooltip';
import { BreakpointObserver, Breakpoints, BreakpointState } from '@angular/cdk/layout';

@Component({
  selector: 'app-report-results',
  standalone: true,
  imports: [ToolbarComponent, MatGridListModule, AgGridAngular, CommonModule, MatIconModule, MatButtonModule, MatTabsModule, MatTooltipModule, ReportParameterEditComponent, AnswerEditComponent],
  templateUrl: './report-results.component.html',
  styleUrl: './report-results.component.scss'
})
export class ReportResultsComponent {

  report: Report;
  blocks: Block[];
  prompts: Prompt[];
  answers: Map<number, Answer>;
  similarities: Map<number, Similarity[]>;
  parameters: Map<number, Parameter[]>;
  uomMap: Map<number, UOM>;

  uomsLoaded: boolean = false;

  isSmallScreen: boolean;

  private dialogRef: MatDialogRef<any> = null;

  private getBlocksSubscription: Subscription;
  private getReportResultsSubscription: Subscription;
  private getPromptsSubscription: Subscription;
  private getParametersSubscription: Subscription;
  private getUOMSubscription: Subscription;
  private deleteSimilaritiesAndAnswersSubscription: Subscription;
  private breakpointObserverSubscription: Subscription;

  constructor(private route: ActivatedRoute, private httpService: HttpService, private toastr: ToastrService, private dialog: MatDialog, private breakpointObserver: BreakpointObserver){}

  ngOnInit(): void {
    const id: number = new Number(this.route.snapshot.params['id']).valueOf();

    this.getReportResultsSubscription = this.httpService.getReportResults(id).subscribe((report: Report) => {
      this.report = report;

      this.similarities = new Map(
        report.similarities?.reduce((acc, similarity) => {
          acc.set(similarity.promptId, [...(acc.get(similarity.promptId) || []), similarity]);
          return acc;
        }, new Map<number, Similarity[]>())
      );

      this.answers = new Map( report.answers?.map(a => [a.promptId, a]) );
    });

    this.getParametersSubscription = this.httpService.getParameters().subscribe((parameters: Parameter[]) => {
      this.parameters = new Map(
        parameters?.reduce((acc, parameter) => {
          acc.set(parameter.promptId, [...(acc.get(parameter.promptId) || []), parameter]);
          return acc;
        }, new Map<number, Parameter[]>())
      );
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
            this.deleteSimilaritiesAndAnswersSubscription = this.httpService.deletePromptOutputsByReport(this.report.id, promptId).subscribe((success: boolean) => {
              if(success){
                this.similarities.delete(promptId);
                this.answers.delete(promptId);
                if(this.parameters?.get(promptId)?.length > 0) {
                  for(let parameter of this.parameters?.get(promptId)) {
                    this.report.reportParameters.delete(parameter.id);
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
    if(this.getReportResultsSubscription) this.getReportResultsSubscription.unsubscribe();
    if(this.getParametersSubscription) this.getParametersSubscription.unsubscribe();
    if(this.getPromptsSubscription) this.getPromptsSubscription.unsubscribe();
    if(this.getUOMSubscription) this.getUOMSubscription.unsubscribe();
    if(this.deleteSimilaritiesAndAnswersSubscription) this.deleteSimilaritiesAndAnswersSubscription.unsubscribe();
    if(this.breakpointObserverSubscription) this.breakpointObserverSubscription.unsubscribe();
  }

}
