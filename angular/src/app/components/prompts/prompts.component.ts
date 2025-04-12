import { Component, OnInit } from '@angular/core';
import { ToolbarComponent } from '../partials/toolbar/toolbar.component';
import { Parameter, Prompt, PromptGroup } from '../../models';
import { MatDialog } from '@angular/material/dialog';
import { GridOptions, IRowNode, ValueFormatterParams, ValueGetterParams, ValueSetterParams } from 'ag-grid-community';
import { Subscription } from 'rxjs';
import { MatGridListModule } from '@angular/material/grid-list';
import { HttpService } from '../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { AgGridAngular } from 'ag-grid-angular';
import { MatButtonModule } from '@angular/material/button';
import { CommonModule } from '@angular/common';
import { EditableListButtonsComponent } from '../base/editable-list-buttons/editable-list-buttons.component';
import { BaseEditableListOrderNumberComponent } from '../base/base-editable-list-order-number.component';
import { MatIconModule } from '@angular/material/icon';
import { MatTooltipModule } from '@angular/material/tooltip';
import { ConfirmationDialogComponent } from '../dialogs/confirmation-dialog/confirmation-dialog.component';
import { BreakpointObserver } from '@angular/cdk/layout';
import { PromptGroupsListComponent } from "./prompt-groups-list/prompt-groups-list.component";
import { AgAutocompleteComponent } from '../partials/ag-autocomplete/ag-autocomplete.component';

@Component({
  selector: 'app-prompts',
  standalone: true,
  imports: [ToolbarComponent, MatGridListModule, MatButtonModule, CommonModule, AgGridAngular, MatIconModule, MatTooltipModule, EditableListButtonsComponent, PromptGroupsListComponent],
  templateUrl: './prompts.component.html',
  styleUrl: './prompts.component.scss'
})
export class PromptsComponent extends BaseEditableListOrderNumberComponent<Prompt> implements OnInit {

  override itemNameSingular: string = 'prompt';
  override itemNamePlural: string = 'prompts';
  override hasUpdateable: boolean = true;
  override alwaysUpdateableFields: string[] = ['name', 'prompt_group'];
  override listData: Prompt[];

  public promptGroups: PromptGroup[];
  public promptGroupsMap: Map<number, string>;

  public parameters: Parameter[];
  public parameterMap: Map<number, string>;
  public parametersLoaded: boolean = false;
  private httpParametersSubscription: Subscription;

  override httpGet = this.httpService.getPrompts.bind(this.httpService); 
  override httpSave = this.httpService.savePrompts.bind(this.httpService); 
  override httpDelete = this.httpService.deletePrompts.bind(this.httpService);

  private httpDeleteOutputsSubscription: Subscription;

  constructor(private httpService: HttpService, toastr: ToastrService, dialog: MatDialog, breakpointObserver: BreakpointObserver) {
    super(toastr, dialog, breakpointObserver);
  }

  ngOnInit(): void {
    this.getListData();
    this.httpParametersSubscription = this.httpService.getParameters().subscribe((parameters: Parameter[]) => {
      this.parameters = parameters;
      this.parameterMap = new Map( this.parameters?.map(c => [c.id, c.displayName ?? '']) );
      setTimeout(() => this.parametersLoaded = true);
    });
  }

  getGridOptions(): GridOptions {
    return {
      columnDefs: [
        {
          ...this.getDefaultOrderNumberColDef()
        },
        {
          colId: 'name',
          headerName: 'Name',
          field: 'name',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agTextCellEditor'
        },
        {
          colId: 'prompt_group',
          headerName: 'Prompt Group',
          field: 'promptGroupId',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: AgAutocompleteComponent,
          cellEditorParams: {
            getOptions: () => this.promptGroups,
            that: this,
            multiple: false,
            dispField: 'name'
          },
          filterValueGetter: (params: ValueGetterParams) => {
            return this.promptGroupsMap.get(params.data.promptGroupId);
          },
          valueGetter: (params: ValueGetterParams) => {
            return params.data.promptGroupId;
          },
          valueSetter: (params: ValueSetterParams) => {
            params.data.promptGroupId = params.newValue?.id;
            return params.newValue?.id !== params.oldValue?.id;
          },
          valueFormatter: (params: ValueFormatterParams) => {
            return this.promptGroupsMap.get(params.value);
          }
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
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: AgAutocompleteComponent,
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
          filterValueGetter: (params: ValueGetterParams) => {
            return params.data.parameterIds?.map(id => this.parameterMap?.get(id) ?? '')?.join(', ');
          },
          valueGetter: (params: ValueGetterParams) => {
            return params.data.parameterIds;
          },
          valueSetter: (params: ValueSetterParams) => {
            params.data.parameterIds = params.newValue;
            return params.newValue !== params.oldValue;
          },
          valueFormatter: (params: ValueFormatterParams) => {
            return params.value?.map(id => this.parameterMap?.get(id) ?? '')?.join(', ');
          }
        }
      ],
      ...this.getDefaultGridParameters() 
    } as GridOptions;
  }

  openDeleteOutputsConfirmationDialog(): void {
    this.dialogRef = this.dialog.open(ConfirmationDialogComponent, {
      data: {
        title: `Purge?`,
        message: `Are you sure you want to purge all outputs for the following prompts? <ul>${ this.selectedListData.reduce((acc, p) => acc+=`<li>${p.name}</li>`, "") }</ul>`,
        confirm: {
          text: `Yes, purge`,
          callback: () => {
            const promptIds: number[] = this.selectedListData.map(p => p.id);
            this.httpDeleteOutputsSubscription = this.httpService.deletePromptOutputs(promptIds).subscribe((success: boolean) => {
              if(success){
                this.gridApi.forEachNode(node => {
                  if(promptIds.includes(node.data.id)){
                    node.data.updatable = true;
                  }
                });

                this.toastr.success(`Successfully purged outputs`);
              }
              else {
                this.toastr.success(`Failed to purge outputs`);
              }
            });
            this.dialogRef.close();
          },
          that: this,
          args: []
        },
        cancel: {
          text: `No, go back`,
          callback: () => {
            this.dialogRef.close();
          },
          that: this,
          args: []
        }
      }
    });
  }

  onPromptGroupsChange(promptGroups: PromptGroup[]): void {
    this.promptGroups = promptGroups;
    this.promptGroupsMap = new Map( promptGroups.map(pg => [pg.id, pg.name]) );
  }

  override preInsertDuplicateRowCallback(newRow: Prompt, index: number): Prompt {
    newRow.parameterIds = [];
    return newRow;
  }

  override ngOnDestroy(): void {
    super.ngOnDestroy();
    if(this.httpDeleteOutputsSubscription) this.httpDeleteOutputsSubscription.unsubscribe();
    if(this.httpParametersSubscription) this.httpParametersSubscription.unsubscribe();
  }
}
