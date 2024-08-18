import { Component } from '@angular/core';
import { ToolbarComponent } from '../partials/toolbar/toolbar.component';
import { MathData, Parameter, Prompt } from '../../models';
import { MatDialog, MatDialogRef } from '@angular/material/dialog';
import { GridApi, GridOptions, GetRowIdParams, GridReadyEvent, IRowNode, ValueFormatterParams } from 'ag-grid-community';
import { Subscription } from 'rxjs';
import { MatGridListModule } from '@angular/material/grid-list';
import { HttpService } from '../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { ConfirmationDialogComponent } from '../dialogs/confirmation-dialog/confirmation-dialog.component';
import { AgGridAngular } from 'ag-grid-angular';
import { MatButtonModule } from '@angular/material/button';
import { CommonModule, Location as NgLocation } from '@angular/common';
import { AgSelectComponent } from '../partials/ag-select/ag-select.component';

@Component({
  selector: 'app-prompts',
  standalone: true,
  imports: [ToolbarComponent, MatGridListModule, MatButtonModule, CommonModule,  AgGridAngular],
  templateUrl: './prompts.component.html',
  styleUrl: './prompts.component.scss'
})
export class PromptsComponent {

  public prompts: Prompt[];
  private gridApi: GridApi;
  public anySelected: boolean;
  
  public parameters: Parameter[];
  public parameterMap: Map<number, string>;

  private dialogRef: MatDialogRef<any> = null;
  private httpGetPromptListSubscription: Subscription;
  private httpGetMathDataSubscription: Subscription;
  private httpSavePromptListSubscription: Subscription;
  private httpDeletePromptSubscription: Subscription;

  constructor(private httpService: HttpService, private dialog: MatDialog, private toastr: ToastrService) {}

  ngOnInit(): void {
    this.httpGetPromptListSubscription = this.httpService.getPromptList().subscribe((prompts) => {
      this.prompts = prompts;
    });

    this.httpGetMathDataSubscription = this.httpService.getMathData().subscribe((data: MathData) => {
      this.parameters = data.parameters;
      this.parameterMap = new Map( this.parameters?.map(c => [c.id, c.displayName ?? '']) );
    });
  }

  getGridOptions(): GridOptions {
    return {
      columnDefs: [
        {
          headerName: 'Order',
          field: 'orderNumber',
          headerCheckboxSelection: true,
          checkboxSelection: true,
          rowDrag: true,
          filter: 'agNumberColumnFilter',
          valueFormatter: (params: ValueFormatterParams) => params.data.id > 0 ? params.data.id : ''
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
          headerName: 'Parameters',
          headerTooltip: 'This is the format we would like to see our answers in.',
          field: 'parameterIds',
          editable: true,
          cellEditor: AgSelectComponent,
          flex: 2,
          cellEditorParams: {
            getOptions: () => this.parameters,
            getDisabled: (thisNode: IRowNode) => {
              let selectedParameterIds: number[] = [];
              this.gridApi?.forEachNode((rowNode: IRowNode, index: number) => {
                if(thisNode.rowIndex !== rowNode.rowIndex){
                  selectedParameterIds.push(...(rowNode.data.parameterIds ?? []));
                }
              });
              return selectedParameterIds;
            },
            that: this,
            multiple: true,
            keyField: 'id',
            dispField: 'displayName'
          },
          valueFormatter: (params: ValueFormatterParams) => {
            return params.value?.map(id => this.parameterMap?.get(id) ?? '')?.join(', ');
          }
        }
      ],
      defaultColDef: { flex: 1 },
      getRowId: (params: GetRowIdParams): string => `${params.data.id}`,
      onGridReady: (params: GridReadyEvent) => { this.gridApi = params.api },
      onSelectionChanged: (_) => this.anySelected = this.gridApi.getSelectedRows()?.length !== 0,
      rowDragManaged: true,
      rowDragMultiRow: true,
      rowSelection: "multiple",
      suppressRowClickSelection: true,
      singleClickEdit: true,
      tooltipShowDelay: 0,
      tooltipHideDelay: 1500,
      tooltipMouseTrack: true
    } as GridOptions;
  }

  newId: number = 0;
  addNewRow(){
    const numRows = this.gridApi.getDisplayedRowCount();

    let newPrompt = {
      id: --this.newId,
      searchPrompt: '',
      llmPrompt: '',
      orderNumber: numRows+1
    } as Prompt;

    let applyTransactionParams = { 
      add: [newPrompt],
      addIndex: numRows
    };
    
    this.gridApi.applyTransaction(applyTransactionParams);
  }

  saveAll() {
    let allPrompts: Prompt[] = [];
    this.gridApi.forEachNode((node, i) => allPrompts.push({...node.data, orderNumber: i+1} as Prompt));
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

  openDeleteConfirmationDialog(){
    if(!this.anySelected) return;

    const selected: Prompt[] = this.gridApi.getSelectedNodes().map((node: IRowNode) => node.data as Prompt);
    let html: string = selected.reduce((acc: string, p: Prompt) => {
        return acc +
        p.searchPrompt ? `<li>` +
        (p.id && p.id > 0 ? `${p.id}` : '') +
        (p.id && p.id > 0 && p.searchPrompt ? ` | ` : '') +
        (p.searchPrompt ? `${p.searchPrompt}` : '') +
        `</li>` : '';
    }, "");

    const theseItems = `these prompts`;
    const thisItem = `this prompt`;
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
            this.deleteSelected(selected);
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

  private deleteSelected(promptsToRemove: Array<Prompt>){
    this.httpDeletePromptSubscription = this.httpService.deletePrompts(promptsToRemove).subscribe(() => {
      this.toastr.success(`${promptsToRemove.length} Prompt(s) deleted`, 'Success');
      const selectedIds = new Set<number>(promptsToRemove.map(prompt => prompt.id));
      this.prompts = this.prompts.filter(prompt => !selectedIds.has(prompt.id));
    });
  }

  ngOnDestroy(): void {
    if(this.httpGetPromptListSubscription) this.httpGetPromptListSubscription.unsubscribe();
    if(this.httpGetMathDataSubscription) this.httpGetMathDataSubscription.unsubscribe();
    if(this.httpSavePromptListSubscription) this.httpSavePromptListSubscription.unsubscribe();
    if(this.httpDeletePromptSubscription) this.httpDeletePromptSubscription.unsubscribe();
  }

}
