import { CommonModule } from '@angular/common';
import { Component, EventEmitter, OnInit, Output } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatGridListModule } from '@angular/material/grid-list';
import { AgGridAngular } from 'ag-grid-angular';
import { Dimension } from '../../../models';
import { GridOptions } from 'ag-grid-community';
import { MatDialog } from '@angular/material/dialog';
import { HttpService } from '../../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { EditableListButtonsComponent } from '../../base/editable-list-buttons/editable-list-buttons.component';
import { BaseEditableListComponent } from '../../base/base-editable-list.component';
import { BreakpointObserver } from '@angular/cdk/layout';

@Component({
  selector: 'app-dimensions-list',
  standalone: true,
  imports: [CommonModule, AgGridAngular, MatGridListModule, MatButtonModule, EditableListButtonsComponent],
  templateUrl: './dimensions-list.component.html',
  styleUrl: './dimensions-list.component.scss'
})
export class DimensionsListComponent extends BaseEditableListComponent<Dimension> implements OnInit {

  override itemNameSingular: string = 'dimension';
  override itemNamePlural: string = 'dimensions';
  override hasOrderNumber: boolean = true;
  override hasUpdateable: boolean = false;
  override listData: Dimension[];

  @Output() dimensionsChange: EventEmitter<Dimension[]> = new EventEmitter<Dimension[]>();

  override httpGet = this.httpService.getDimensions.bind(this.httpService); 
  override httpSave = this.httpService.saveDimensions.bind(this.httpService); 
  override httpDelete = this.httpService.deleteDimensions.bind(this.httpService);

  constructor(private httpService: HttpService, toastr: ToastrService, dialog: MatDialog, breakpointObserver: BreakpointObserver) {
    super(toastr, dialog, breakpointObserver);
  }

  ngOnInit(): void {
    this.getListData();
  }

  override httpGetCallback(retrievedListData?: Dimension[]): void {
    this.dimensionsChange.emit(retrievedListData);
  }

  override httpSaveCallback(oldRowsToSave: Dimension[], newSavedRows: Dimension[]): void {
    this.dimensionsChange.emit([...this.listData, ...newSavedRows]);
  }

  override httpDeleteCallback(deleted: Dimension[]): void {
    const deletedIds = deleted.map(pg => pg.id);
    const promptGroups = this.listData.filter(pg => !deletedIds.includes(pg.id));
    this.dimensionsChange.emit(promptGroups);
  }

  override syncListDataCallback(allListData?: Dimension[]): void {
    this.dimensionsChange.emit(allListData);
  }

  getGridOptions(): GridOptions {
    return {
      columnDefs: [
        {
          ...this.getDefaultIDColDef()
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
