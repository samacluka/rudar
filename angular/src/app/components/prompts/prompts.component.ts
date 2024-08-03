import { Component } from '@angular/core';
import { ToolbarComponent } from '../partials/toolbar/toolbar.component';
import { Prompt } from '../../models';
import { MatDialog, MatDialogRef } from '@angular/material/dialog';
import { GridApi, GridOptions, GetRowIdParams, GridReadyEvent, IRowNode } from 'ag-grid-community';
import { Subscription } from 'rxjs';
import { MatGridListModule } from '@angular/material/grid-list';
import { HttpService } from '../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { ConfirmationDialogComponent } from '../dialogs/confirmation-dialog/confirmation-dialog.component';
import { AgGridAngular } from 'ag-grid-angular';
import { MatButtonModule } from '@angular/material/button';
import { CommonModule, Location as NgLocation } from '@angular/common';

@Component({
  selector: 'app-prompts',
  standalone: true,
  imports: [ToolbarComponent, MatGridListModule, MatButtonModule, CommonModule,  AgGridAngular],
  templateUrl: './prompts.component.html',
  styleUrl: './prompts.component.scss'
})
export class PromptsComponent {

  public prompts: Prompt[];
  private dialogRef: MatDialogRef<any> = null;
  private gridApi: GridApi;
  public numSelected: number;

  private httpGetPromptListSubscription: Subscription;
  private httpSavePromptListSubscription: Subscription;
  private httpDeletePromptSubscription: Subscription;

  constructor(private httpService: HttpService, private dialog: MatDialog, private toastr: ToastrService, private ngLocation: NgLocation) {}

  ngOnInit(): void {
    this.getBudgets();
  }

  private getBudgets(){
    this.httpGetPromptListSubscription = this.httpService.getPromptList().subscribe((prompts) => {
      this.prompts = prompts;
    });
  }

  getGridOptions(): GridOptions {
    return {
      columnDefs: [
        {
          headerName: 'Order',
          field: 'orderNum',
          headerCheckboxSelection: true,
          checkboxSelection: true,
          rowDrag: true,
          filter: 'agNumberColumnFilter'
        },
        {
          headerName: 'Search Prompt',
          headerTooltip: 'This is the text that is used to search the report (ctrl+f).',
          field: 'searchPrompt',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agLargeTextCellEditor',
          cellEditorPopup: true,
          flex: 2
        },
        {
          headerName: 'LLM Prompt',
          headerTooltip: 'This is the text that is sent to Open AI to answer. This can be rather open ended.',
          field: 'llmPrompt',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agLargeTextCellEditor',
          cellEditorPopup: true,
          flex: 2
        },
        {
          headerName: 'LLM Output Format',
          headerTooltip: 'This is the format we would like to see our answers in.',
          field: 'llmOutputFormat',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agLargeTextCellEditor',
          cellEditorPopup: true,
          flex: 2
        }
      ],
      defaultColDef: { flex: 1 },
      getRowId: (params: GetRowIdParams): string => `${params.data.id}`,
      onGridReady: (params: GridReadyEvent) => { this.gridApi = params.api },
      onSelectionChanged: (_) => this.numSelected = this.gridApi.getSelectedRows()?.length,
      rowDragManaged: true,
      rowDragMultiRow: true,
      rowSelection: "multiple",
      suppressRowClickSelection: true,
      singleClickEdit: true
    } as GridOptions;
  }

  createNewBudget(){
    const numRows = this.gridApi.getDisplayedRowCount();

    let newPrompt = {
      searchPrompt: '',
      llmPrompt: '',
      orderNum: numRows+1
    } as Prompt;

    let applyTransactionParams = { 
      add: [newPrompt],
      addIndex: numRows
    };
    
    this.gridApi.applyTransaction(applyTransactionParams);
  }

  openDeletePromptsConfirmationDialog(){
    if(this.numSelected === 0) return;

    const selectedPrompts: Prompt[] = this.gridApi.getSelectedNodes().map((node: IRowNode) => node.data as Prompt);
    let html: string = selectedPrompts.reduce((acc: string, prompt: Prompt) => {
      return acc +
        `<li>` +
        (prompt.id ? `${prompt.id}` : '') +
        (prompt.id && prompt.searchPrompt ? ` | ` : '') +
        (prompt.searchPrompt ? `${prompt.searchPrompt}` : '') +
        `</li>`;
    }, "");

    const theseItems = `these prompts`;
    const thisItem = `this prompt`;
    const message = `Are you sure you would like to delete ${selectedPrompts.length > 1 ? theseItems : thisItem}?`;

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
            this.deleteSelectedPrompts(selectedPrompts);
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

  savePrompts() {
    let allPrompts: Prompt[] = [];
    this.gridApi.forEachNode((node, i) => allPrompts.push({...node.data, orderNum: i+1} as Prompt));
    this.httpSavePromptListSubscription = this.httpService.savePrompts(allPrompts).subscribe((newPrompts: Prompt[]) => {
      if(newPrompts.length){
        this.toastr.success(`Successfully saved prompt(s)`, 'Success');
        this.gridApi.applyTransaction({remove: allPrompts});
        this.gridApi.applyTransaction({add: newPrompts});
      }
      else {
        this.toastr.error(`There was a problem while saving the prompt(s)`, 'Error');
      }
    });
  }

  private deleteSelectedPrompts(promptsToRemove: Array<Prompt>){
    this.httpDeletePromptSubscription = this.httpService.deletePrompts(promptsToRemove).subscribe(() => {
      this.toastr.success(`${promptsToRemove.length} Prompt(s) deleted`, 'Success');
      const selectedPromptIds = new Set<number>(promptsToRemove.map(prompt => prompt.id));
      this.prompts = this.prompts.filter(prompt => !selectedPromptIds.has(prompt.id));
    });
  }

  ngOnDestroy(): void {
    if(this.httpGetPromptListSubscription) this.httpGetPromptListSubscription.unsubscribe();
    if(this.httpSavePromptListSubscription) this.httpSavePromptListSubscription.unsubscribe();
    if(this.httpDeletePromptSubscription) this.httpDeletePromptSubscription.unsubscribe();
  }

}
