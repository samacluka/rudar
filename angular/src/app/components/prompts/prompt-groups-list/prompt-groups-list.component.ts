import { CommonModule } from '@angular/common';
import { Component, EventEmitter, OnInit, Output } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatGridListModule } from '@angular/material/grid-list';
import { AgGridAngular } from 'ag-grid-angular';
import { Prompt, PromptGroup } from '../../../models';
import { GridOptions } from 'ag-grid-community';
import { MatDialog } from '@angular/material/dialog';
import { HttpService } from '../../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { EditableListButtonsComponent } from '../../base/editable-list-buttons/editable-list-buttons.component';
import { BaseEditableListComponent } from '../../base/base-editable-list.component';
import { BreakpointObserver } from '@angular/cdk/layout';

@Component({
  selector: 'app-prompt-groups-list',
  standalone: true,
  imports: [CommonModule, AgGridAngular, MatGridListModule, MatButtonModule, EditableListButtonsComponent],
  templateUrl: './prompt-groups-list.component.html',
  styleUrl: './prompt-groups-list.component.scss'
})
export class PromptGroupsListComponent extends BaseEditableListComponent<PromptGroup> implements OnInit {

  override itemNameSingular: string = 'prompt group';
  override itemNamePlural: string = 'prompt groups';
  override hasOrderNumber: boolean = true;
  override hasUpdateable: boolean = false;
  override listData: PromptGroup[];

  @Output() promptGroupsChange: EventEmitter<PromptGroup[]> = new EventEmitter<PromptGroup[]>();

  override httpGet = this.httpService.getPromptGroups.bind(this.httpService); 
  override httpSave = this.httpService.savePromptGroups.bind(this.httpService); 
  override httpDelete = this.httpService.deletePromptGroups.bind(this.httpService);

  constructor(private httpService: HttpService, toastr: ToastrService, dialog: MatDialog, breakpointObserver: BreakpointObserver) {
    super(toastr, dialog, breakpointObserver);
  }

  ngOnInit(): void {
    this.getListData();
  }

  override httpGetCallback(retrievedListData?: PromptGroup[]): void {
    this.promptGroupsChange.emit(retrievedListData);
  }

  override httpSaveCallback(oldRowsToSave: PromptGroup[], newSavedRows: PromptGroup[]): void {
    this.promptGroupsChange.emit([...this.listData, ...newSavedRows]);
  }

  override httpDeleteCallback(deleted: PromptGroup[]): void {
    const deletedIds = deleted.map(pg => pg.id);
    const promptGroups = this.listData.filter(pg => !deletedIds.includes(pg.id));
    this.promptGroupsChange.emit(promptGroups);
  }

  override syncListDataCallback(allListData?: PromptGroup[]): void {
    this.promptGroupsChange.emit(allListData);
  }

  getGridOptions(): GridOptions {
    return {
      columnDefs: [
        {
          ...this.getDefaultOrderNumberColDef()
        },
        {
          headerName: 'Name',
          field: 'name',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agTextCellEditor'
        }
      ],
      ...this.getDefaultGridParameters()
    } as GridOptions;
  }

}
