import { CommonModule } from '@angular/common';
import { Component, Inject, OnInit } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MAT_DIALOG_DATA, MatDialogModule, MatDialogRef } from '@angular/material/dialog';
import { MatIconModule } from '@angular/material/icon';
import { Subscription } from 'rxjs';
import { HttpService } from '../../../../services/http.service';
import { Batch, Parameter, Prompt, PromptGroup, STEP, Step, SystemSettings } from '../../../../models';
import { ToastrService } from 'ngx-toastr';
import { MatGridListModule } from '@angular/material/grid-list';
import { MatFormFieldModule } from '@angular/material/form-field';
import { FormsModule, ReactiveFormsModule } from '@angular/forms';
import { MatRadioModule } from '@angular/material/radio';
import { MatSelectModule } from '@angular/material/select';
import { MatInputModule } from '@angular/material/input';
import { GridOptions, ValueFormatterParams, ValueGetterParams, GetRowIdParams, GridApi, GridReadyEvent } from 'ag-grid-community';
import { AgGridModule } from 'ag-grid-angular';
import { Router } from '@angular/router';
import { BreakpointObserver, Breakpoints } from '@angular/cdk/layout';

@Component({
  selector: 'app-run-batch-dialog',
  standalone: true,
  imports: [CommonModule, MatDialogModule, MatButtonModule, MatIconModule, MatGridListModule, MatFormFieldModule, ReactiveFormsModule, FormsModule, MatRadioModule, MatSelectModule, MatInputModule, AgGridModule],
  templateUrl: './run-batch-dialog.component.html',
  styleUrl: './run-batch-dialog.component.scss'
})
export class RunBatchDialogComponent implements OnInit {

  STYLE_SELECTED = 1
  STYLE_FILTERED = 2

  batchName: string;
  batchStyle: number;
  startStep: Step;
  endStep: Step;
  selectedPromptIds: Set<number> = new Set();

  promptGroupNames: Map<number, string>;
  prompts: Prompt[];
  parameters: Parameter[];
  steps: Step[];
  parametersMap: Map<number, Parameter>;
  systemSettings: SystemSettings;

  gridApi: GridApi;

  isSmallScreen: boolean;

  breakpointObserverSubscription: Subscription;
  getPromptGroupsSubscription: Subscription;
  httpGetPromptsSubscription: Subscription;
  httpGetStepsSubscription: Subscription;
  getSystemSettingSubscription: Subscription;
  httpRunBatchSubscription: Subscription;

  constructor(private httpService: HttpService, private toastr: ToastrService, private router: Router, private breakpointObserver: BreakpointObserver, public dialogRef: MatDialogRef<RunBatchDialogComponent>, @Inject(MAT_DIALOG_DATA) public data: any) {
    this.parametersMap = new Map( data.parameters?.map(p => [p.id, p]) );
  }

  ngOnInit(): void {
    this.getPromptGroupsSubscription = this.httpService.getPromptGroups().subscribe((promptGroups: PromptGroup[]) => {
      this.promptGroupNames = new Map(promptGroups.map(pg => [pg.id, pg.name]));
    });

    this.httpGetPromptsSubscription = this.httpService.getPromptList().subscribe((prompts: Prompt[]) => {
      this.prompts = prompts;
    });

    this.httpGetStepsSubscription = this.httpService.getAllSteps().subscribe((steps: Step[]) => {
      this.steps = steps;
    });

    this.getSystemSettingSubscription = this.httpService.getSystemSettings().subscribe((systemSettings: SystemSettings) => {
      this.systemSettings = systemSettings;
    });

    this.breakpointObserverSubscription = this.breakpointObserver.observe([Breakpoints.XSmall, Breakpoints.Small, Breakpoints.Handset]).subscribe(result => {
      this.isSmallScreen = result.matches;
    });
  }

  dispParameters(parameterIds: number[]){
    return parameterIds.map(id => this.parametersMap?.get(id)?.displayName).join(' | ');
  }

  disallowedByConfig(step: Step): boolean {
    if(step.id === STEP.REPORT_DISSECTION){
      return !this.systemSettings.isDiskEnabled;
    }
    else if(this.systemSettings.allowedSteps[step.id] !== undefined && this.systemSettings.allowedSteps[step.id] !== null){
      return !this.systemSettings.allowedSteps[step.id];
    }
    return true;
  }

  
  takesALongTime(){
    return this.startStep?.orderNumber <= STEP.EMBEDDING_GENERATION && this.endStep?.orderNumber >= STEP.EMBEDDING_GENERATION;
  }

  costsMoney(){
    return this.startStep?.orderNumber <= STEP.ANSWERS_EXTRACTION && this.endStep?.orderNumber >= STEP.ANSWERS_EXTRACTION;
  }

  requiresPrompts(): boolean {
    const must_run_similarities_step: boolean = this.startStep?.orderNumber <= STEP.SIMILARITIES_COMPARISON && this.endStep?.orderNumber >= STEP.SIMILARITIES_COMPARISON;
    const must_run_answers_step: boolean = this.startStep?.orderNumber <= STEP.ANSWERS_EXTRACTION && this.endStep?.orderNumber >= STEP.ANSWERS_EXTRACTION;
    
    const implicit_run_similarities_steps: boolean = !must_run_similarities_step && must_run_answers_step;

    return must_run_answers_step || must_run_similarities_step || implicit_run_similarities_steps;
  }

  canProceed(){
    const hasName = !!this.batchName;
    const validPromptSelection = !this.requiresPrompts() || this.selectedPromptIds.size !== 0;
    const stepsDefined = !!this.startStep && !!this.endStep;

    const basics = hasName && validPromptSelection && stepsDefined;

    if(this.batchStyle == this.STYLE_SELECTED){
      return this.data.anySelected && basics;
    }
    else if(this.batchStyle == this.STYLE_FILTERED){
      return validPromptSelection && basics;
    }

    return false;
  }

  getGridOptions(): GridOptions {
    return {
      columnDefs: [
        {
          headerName: 'Order',
          field: 'orderNumber',
          headerCheckboxSelection: true,
          headerCheckboxSelectionFilteredOnly: true,
          checkboxSelection: true,
          filter: 'agNumberColumnFilter',
          minWidth: 130
        },
        {
          headerName: 'Name',
          field: 'name',
          filter: 'agTextColumnFilter',
          flex: 2
        },
        {
          headerName: 'Prompt Group',
          filter: 'agTextColumnFilter',
          flex: 2,
          valueGetter: (params: ValueGetterParams) => {
            return params.data.promptGroupId;
          },
          valueFormatter: (params: ValueFormatterParams) => {
            return this.promptGroupNames.get(params.value);
          },
          filterValueGetter: (params: ValueGetterParams) => {
            return this.promptGroupNames.get(params.data.promptGroupId);
          }
        },
        {
          headerName: 'Parameters',
          filter: 'agTextColumnFilter',
          flex: 2,
          valueGetter: (params: ValueGetterParams) => {
            return params.data.parameterIds;
          },
          valueFormatter: (params: ValueFormatterParams) => {
            return params.value?.map(id => this.parametersMap?.get(id)?.displayName ?? '')?.join(', ');
          },
          filterValueGetter: (params: ValueGetterParams) => {
            return params.data.parameterIds?.map(id => this.parametersMap?.get(id)?.displayName ?? '')?.join(', ');
          }
        }
      ],
      defaultColDef: { flex: 1, minWidth: 200, suppressMovable: this.isSmallScreen },
      getRowId: (params: GetRowIdParams): string => `${params.data.id}`,
      onGridReady: (params: GridReadyEvent) => { this.gridApi = params.api },
      onSelectionChanged: (_) => {
        this.selectedPromptIds = new Set();
        this.gridApi.getSelectedRows().forEach((prompt: Prompt) => {
          this.selectedPromptIds.add(prompt.id);
        });
      },
      rowSelection: "multiple",
      suppressRowClickSelection: true,
    } as GridOptions;
  }

  runBatch(): void {
    const runBatchRequest = {
      name: this.batchName,
      promptIds: [...this.selectedPromptIds],
      startStepId: this.startStep.id,
      endStepId: this.endStep.id
    };

    if(this.batchStyle == this.STYLE_SELECTED){
      runBatchRequest['reports'] = this.data.selectedReports;
    } else if(this.batchStyle == this.STYLE_FILTERED) {
      this.data.that.saveDirty();
      runBatchRequest['listQuery'] = this.data.listQuery;
    } else {
      console.error(`The impossible happened! - Batch style besides selected or filtered was selected.`);
      return;
    }

    this.httpRunBatchSubscription = this.httpService.runBatch(runBatchRequest).subscribe((batch: Batch) => {
      if(this.data.selectedReports.length){
        this.data.that.applyGridTransaction.call(this.data.that, {update: this.data.selectedReports});
      }

      if(batch && batch.id){
        this.router.navigate(['batches', batch.id]);
        this.dialogRef.close();
      }
      else {
        this.toastr.error(`There was a problem with creating the batch process.`);
      }
    });
  }

  ngOnDestroy(): void {
    if(this.httpGetPromptsSubscription) this.httpGetPromptsSubscription.unsubscribe();
    if(this.httpGetStepsSubscription) this.httpGetStepsSubscription.unsubscribe();
    if(this.getSystemSettingSubscription) this.getSystemSettingSubscription.unsubscribe();
    if(this.httpRunBatchSubscription) this.httpRunBatchSubscription.unsubscribe();
  }


}
