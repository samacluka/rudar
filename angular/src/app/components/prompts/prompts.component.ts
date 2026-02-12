import { Component, OnInit } from '@angular/core';
import { ToolbarComponent } from '../partials/toolbar/toolbar.component';
import { Parameter, Prompt, PromptGroup } from '../../models';
import { MatDialog } from '@angular/material/dialog';
import { GridOptions, IRowNode, ValueFormatterParams, ValueGetterParams } from 'ag-grid-community';
import { Subscription } from 'rxjs';
import { MatGridListModule } from '@angular/material/grid-list';
import { HttpService } from '../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { AgGridAngular } from 'ag-grid-angular';
import { MatButtonModule } from '@angular/material/button';
import { EditableListButtonsComponent } from '../base/editable-list-buttons/editable-list-buttons.component';
import { MatIconModule } from '@angular/material/icon';
import { MatTooltipModule } from '@angular/material/tooltip';
import { ConfirmationDialogComponent } from '../dialogs/confirmation-dialog/confirmation-dialog.component';
import { BreakpointObserver } from '@angular/cdk/layout';
import { PromptGroupsListComponent } from "./prompt-groups-list/prompt-groups-list.component";
import { AutocompleteEditorComponent } from '../partials/autocomplete-editor.component';
import { BaseEditableListProtectedColumnComponent } from '../base/base-editable-list-protected-columns';

@Component({
    selector: 'app-prompts',
    imports: [ToolbarComponent, MatGridListModule, MatButtonModule, AgGridAngular, MatIconModule, MatTooltipModule, EditableListButtonsComponent, PromptGroupsListComponent],
    templateUrl: './prompts.component.html',
    styleUrl: './prompts.component.scss'
})
export class PromptsComponent extends BaseEditableListProtectedColumnComponent<Prompt> implements OnInit {

  override itemNameSingular: string = 'prompt';
  override itemNamePlural: string = 'prompts';
  
  override nonProtectedFields: string[] = ['name', 'prompt_group'];

  public promptGroups: PromptGroup[];
  public promptGroupsMap: Map<number, string>;
  public promptMap: Map<number, string>;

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

  override httpGetCallback(retrievedListData?: Prompt[]): void {
    this.refreshPromptMap(retrievedListData);
  }

  override httpSaveCallback(oldRowsToSave: Prompt[], newSavedRows: Prompt[]): void {
    this.refreshPromptMap();
  }

  override httpDeleteCallback(deleted: Prompt[]): void {
    this.refreshPromptMap();
  }

  override syncListDataCallback(allListData?: Prompt[]): void {
    this.refreshPromptMap(allListData);
  }

  private refreshPromptMap(prompts: Prompt[] = null): void {
    const map = new Map<number, string>();
    const source = prompts ?? this.listData;
    (source ?? []).forEach(prompt => {
      map.set(prompt.id, prompt.name ?? '');
    });
    this.promptMap = map;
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
          cellEditor: AutocompleteEditorComponent,
          cellEditorParams: {
            getOptions: () => this.promptGroups,
            that: this,
            multiple: false,
            getKey: (option: any) => option.id,
            getDisp: (option: any) => option.name
          },
          filterValueGetter: (params: ValueGetterParams) => {
            return this.promptGroupsMap.get(params.data.promptGroupId);
          },
          valueFormatter: (params: ValueFormatterParams) => {
            return this.promptGroupsMap.get(params.value);
          }
        },
        {
          headerName: 'Text',
          field: 'text',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agLargeTextCellEditor',
          cellEditorPopup: true,
          flex: 3
        },
        {
          headerName: 'Parameters',
          headerTooltip: 'This is the format we would like to see our answers in.',
          field: 'parameterIds',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: AutocompleteEditorComponent,
          flex: 2,
          cellEditorParams: {
            getOptions: () => this.parameters,
            getDisabledKeys: (thisNode: IRowNode) => {
              let selectedParameterIds: number[] = [];
              this.gridApi?.forEachNode((rowNode: IRowNode, index: number) => {
                if(thisNode.rowIndex !== rowNode.rowIndex){
                  selectedParameterIds.push(...(rowNode.data.parameterIds ?? []));
                }
              });
              return selectedParameterIds;
            },
            multiple: true,
            getKey: (option: any) => option.id,
            getDisp: (option: any) => option.displayName
          },
          filterValueGetter: (params: ValueGetterParams) => {
            return params.data.parameterIds?.map(id => this.parameterMap?.get(id) ?? '')?.join(', ');
          },
          valueFormatter: (params: ValueFormatterParams) => {
            return params.value?.map(id => this.parameterMap?.get(id) ?? '')?.join(', ');
          }
        },
        {
          headerName: 'Chained Prompts',
          field: 'chainedPromptIds',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: AutocompleteEditorComponent,
          flex: 2,
          cellEditorParams: {
            getOptions: () => this.listData,
            getDisabledKeys: (thisNode: IRowNode) => {
              let disabled: number[] = [];
              this.gridApi?.forEachNode((rowNode: IRowNode, index: number) => {
                if(rowNode.data.orderNumber >= thisNode.data.orderNumber){
                  disabled.push(rowNode.data.id);
                }
              });
              return disabled;
            },
            multiple: true,
            getKey: (option: any) => option.id,
            getDisp: (option: any) => option.name
          },
          filterValueGetter: (params: ValueGetterParams) => {
            return params.data.chainedPromptIds?.map(id => this.promptMap?.get(id) ?? '')?.join(', ');
          },
          valueFormatter: (params: ValueFormatterParams) => {
            return params.value?.map(id => this.promptMap?.get(id) ?? '')?.join(', ');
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
    newRow.chainedPromptIds = [];
    return newRow;
  }

  override ngOnDestroy(): void {
    super.ngOnDestroy();
    if(this.httpDeleteOutputsSubscription) this.httpDeleteOutputsSubscription.unsubscribe();
    if(this.httpParametersSubscription) this.httpParametersSubscription.unsubscribe();
  }
}
