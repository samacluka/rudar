import { Component, ViewChild } from '@angular/core';
import { ToolbarComponent } from '../../../partials/toolbar/toolbar.component';
import { MatGridListModule } from '@angular/material/grid-list';
import { ActivatedRoute } from '@angular/router';
import { HttpService } from '../../../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { finalize, Subscription } from 'rxjs';
import { Answer, Report, Similarity } from "../../../../models";
import { AgGridAngular } from 'ag-grid-angular';
import { GridOptions, GetRowIdParams, CellClickedEvent } from 'ag-grid-community';
import { CommonModule } from '@angular/common';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatInputModule } from '@angular/material/input';
import { FormsModule } from '@angular/forms';
import { MatIconModule } from '@angular/material/icon';
import { MatButtonModule } from '@angular/material/button';
import { MatDialog, MatDialogRef } from '@angular/material/dialog';
import { ConfirmationDialogComponent } from '../../../dialogs/confirmation-dialog/confirmation-dialog.component';

type SimilarityHashMap = {[key: number]: Similarity[]};
type AnswerHashMap = {[key: number]: Answer};

@Component({
  selector: 'app-report-results',
  standalone: true,
  imports: [ToolbarComponent, MatGridListModule, AgGridAngular, CommonModule, FormsModule, MatFormFieldModule, MatInputModule, MatIconModule, MatButtonModule],
  templateUrl: './report-results.component.html',
  styleUrl: './report-results.component.scss'
})
export class ReportResultsComponent {

  report: Report;
  similarities: SimilarityHashMap;
  answers: AnswerHashMap;
  keys: Array<number>;
  searchText: string;

  private dialogRef: MatDialogRef<any> = null;

  private getReportResultsSubscription: Subscription;
  private searchPDFSubscription: Subscription;
  private deleteSimilaritiesAndAnswersSubscription: Subscription;

  constructor(private route: ActivatedRoute, private httpService: HttpService, private toastr: ToastrService, private dialog: MatDialog){}

  ngOnInit(): void {
    const id: number = new Number(this.route.snapshot.params['id']).valueOf();
    this.getReportResultsSubscription = this.httpService.getReportResults(id).subscribe((report: Report) => {
      this.report = report;
      this.similarities = this.groupSimilarities(report.similarities);
      this.answers = this.groupAnswers(report.answers);
      this.keys = [...new Set(Object.keys(this.similarities).map(id => typeof id === 'string' ? parseInt(id) : id))].sort((a, b) => a > b ? 1 : -1);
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
            console.log(event);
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

  promptLessIndex: number = 0;
  private groupSimilarities(objs: Similarity[]): SimilarityHashMap {
    let hashMap: SimilarityHashMap = {};
    let promptLessKey: string;
    let promptLessMap: {[key: string]: number} = {};

    objs.forEach(obj => {
      let orderNum = obj.prompt?.orderNum;
      let key: number = typeof orderNum == 'string' ? parseInt(orderNum) : orderNum;

      if(!key){
        promptLessKey = obj['promptText'];
        if(!!promptLessMap[promptLessKey]) {
          key = promptLessMap[promptLessKey];
        }
        else {
          key = --this.promptLessIndex;
          promptLessMap[promptLessKey] = key;
        }
      }

      if(!hashMap[key]){
        hashMap[key] = [];
      }

      hashMap[key].push(obj);
    });

    return hashMap;
  }

  private groupAnswers(objs: Answer[]): AnswerHashMap {
    let hashMap: AnswerHashMap = {};

    objs.forEach(obj => {
      let orderNum = obj.prompt?.orderNum;
      let key: number = typeof orderNum == 'string' ? parseInt(orderNum) : orderNum;
      hashMap[key] = obj;
    });

    return hashMap;
  }

  searching: boolean = false;
  searchPDF(): void {
    if(!this.report.id || !this.searchText.trim().length) {
      this.toastr.error(`Invalid question or report`, 'Error');
    }

    this.searching = true
    this.searchPDFSubscription = this.httpService.searchPDF(this.report.id, this.searchText)
    .pipe(finalize(() => this.searching = false))
    .subscribe((similarities: Similarity[]) => {
      let newIdsMap = this.groupSimilarities(similarities);
      let newIds = Object.keys(newIdsMap).map(id => typeof id === 'string' ? parseInt(id) : id).sort((a, b) => a > b ? 1 : -1);
      this.similarities = Object.assign({}, this.similarities, newIdsMap);
      this.keys.unshift(...newIds);
      this.searchText = '';
    });
  }

  openDeleteResultsConfirmationDialog(key: number){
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
            let similarities: Similarity[] = this.similarities[key] as Similarity[];
            let answer: Answer = this.answers[key] as Answer;
            this.deleteSimilaritiesAndAnswersSubscription = this.httpService.deleteSimilaritiesAndAnswers(similarities, answer).subscribe(() => {
              delete this.similarities[key];
              delete this.answers[key];
              this.keys = this.keys.filter(k => k != key);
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
    if(this.searchPDFSubscription) this.searchPDFSubscription.unsubscribe();
    if(this.deleteSimilaritiesAndAnswersSubscription) this.deleteSimilaritiesAndAnswersSubscription.unsubscribe();
  }

}
