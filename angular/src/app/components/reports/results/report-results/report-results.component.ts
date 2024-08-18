import { Component } from '@angular/core';
import { ToolbarComponent } from '../../../partials/toolbar/toolbar.component';
import { MatGridListModule } from '@angular/material/grid-list';
import { ActivatedRoute } from '@angular/router';
import { HttpService } from '../../../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { Subscription } from 'rxjs';
import { Answer, MathData, Parameter, Prompt, Report, ReportParameter, Similarity } from "../../../../models";
import { AgGridAngular } from 'ag-grid-angular';
import { GridOptions, GetRowIdParams, CellClickedEvent } from 'ag-grid-community';
import { CommonModule } from '@angular/common';
import { MatIconModule } from '@angular/material/icon';
import { MatButtonModule } from '@angular/material/button';
import { MatDialog, MatDialogRef } from '@angular/material/dialog';
import { ConfirmationDialogComponent } from '../../../dialogs/confirmation-dialog/confirmation-dialog.component';
import { ReportParameterEditComponent } from '../report-parameter-edit/report-parameter-edit.component';

@Component({
  selector: 'app-report-results',
  standalone: true,
  imports: [ToolbarComponent, MatGridListModule, AgGridAngular, CommonModule, MatIconModule, MatButtonModule, ReportParameterEditComponent],
  templateUrl: './report-results.component.html',
  styleUrl: './report-results.component.scss'
})
export class ReportResultsComponent {

  report: Report;
  similarities: Map<number, Similarity[]>;
  answers: Map<number, Answer>;
  prompts: Prompt[];
  parameters: Map<number, Parameter[]>;

  private dialogRef: MatDialogRef<any> = null;

  private getReportResultsSubscription: Subscription;
  private getMathDataSubscription: Subscription;
  private getPromptsSubscription: Subscription;
  private deleteSimilaritiesAndAnswersSubscription: Subscription;

  constructor(private route: ActivatedRoute, private httpService: HttpService, private toastr: ToastrService, private dialog: MatDialog){}

  ngOnInit(): void {
    const id: number = new Number(this.route.snapshot.params['id']).valueOf();
    this.getReportResultsSubscription = this.httpService.getReportResults(id).subscribe((report: Report) => {
      this.report = report;

      this.similarities = new Map(
        report.similarities?.reduce((acc, Similarity) => {
          acc.set(Similarity.promptId, [...(acc.get(Similarity.promptId) || []), Similarity]);
          return acc;
        }, new Map<number, Similarity[]>())
      );

      this.answers = new Map( report.answers?.map(a => a[a.prompId, a.answer]) );
    });

    this.getMathDataSubscription = this.httpService.getMathData().subscribe((mathData: MathData) => {
      this.parameters = new Map(
        mathData?.parameters?.reduce((acc, parameter) => {
          acc.set(parameter.promptId, [...(acc.get(parameter.promptId) || []), parameter]);
          return acc;
        }, new Map<number, Parameter[]>())
      );
    });

    this.getPromptsSubscription = this.httpService.getPromptList().subscribe((prompts: Prompt[]) => {
      this.prompts = prompts;
    });
  }

  getGridOptions(): GridOptions {
    return {
      columnDefs: [
        {
          headerName: 'Page Number',
          field: 'block.pageNum',
          filter: 'agNumberColumnFilter'
        },
        {
          headerName: 'Text',
          field: 'block.text',
          filter: 'agTextColumnFilter',
          flex: 5,
          onCellClicked: (event: CellClickedEvent) => {
            this.dialogRef = this.dialog.open(ConfirmationDialogComponent, {
              height: "60%",
              width: "60%",
              data: {
                title: `Page: ${event.data.block?.pageNum} | Relatedness: ${Math.round((event.data.relatedness ?? 0) * 100)}%`,
                allowCloseWithoutAction: true,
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
          valueFormatter: (params) => Math.round(params.value * 100)
        },
      ],
      defaultColDef: { flex: 1 },
      getRowId: (params: GetRowIdParams): string => `${params.data.id}`,
      singleClickEdit: true
    } as GridOptions;
  }

  getReportParameter(parameterId: number): ReportParameter {
    return this.report?.reportParameters?.get(parameterId) ?? null;
  }

  openDeleteResultsConfirmationDialog(promptId: number){
    this.dialogRef = this.dialog.open(ConfirmationDialogComponent, {
      height: "60%",
      width: "40%",
      data: {
        title: `Delete?`,
        allowCloseWithoutAction: true,
        message: `Are you sure you would like to delete these results?`,
        confirm: {
          text: `Confirm`,
          callback: () => {
            let similarities: Similarity[] = this.similarities?.get(promptId) as Similarity[];
            let answer: Answer = this.answers?.get(promptId) as Answer;
            this.deleteSimilaritiesAndAnswersSubscription = this.httpService.deleteSimilaritiesAndAnswers(similarities, answer).subscribe(() => {
              this.similarities.delete(promptId);
              this.answers.delete(promptId);
              this.dialogRef.close();
              this.toastr.success(`Successfully removed results.`, 'Success');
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
    if(this.getReportResultsSubscription) this.getReportResultsSubscription.unsubscribe();
    if(this.getMathDataSubscription) this.getMathDataSubscription.unsubscribe();
    if(this.getPromptsSubscription) this.getPromptsSubscription.unsubscribe();
    if(this.deleteSimilaritiesAndAnswersSubscription) this.deleteSimilaritiesAndAnswersSubscription.unsubscribe();
  }

}
