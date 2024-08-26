import { CommonModule } from '@angular/common';
import { Component, EventEmitter, Output } from '@angular/core';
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

@Component({
  selector: 'app-dimensions-list',
  standalone: true,
  imports: [CommonModule, AgGridAngular, MatGridListModule, MatButtonModule, EditableListButtonsComponent],
  templateUrl: './dimensions-list.component.html',
  styleUrl: './dimensions-list.component.scss'
})
export class DimensionsListComponent extends BaseEditableListComponent<Dimension> {

  itemNameSingular: string = 'dimension';
  itemNamePlural: string = 'dimensions';

  public listData: Dimension[];

  @Output() dimensionsChange: EventEmitter<Dimension[]> = new EventEmitter<Dimension[]>();

  httpGet = this.httpService.getDimensions.bind(this.httpService); 
  httpSave = this.httpService.saveDimensions.bind(this.httpService); 
  httpDelete = this.httpService.deleteDimensions.bind(this.httpService);

  constructor(private httpService: HttpService, toastr: ToastrService, dialog: MatDialog) {
    super(toastr, dialog)
  }

  ngOnInit(): void {
    this.getListData();
  }

  override httpGetCallback(retrievedListData?: Dimension[]): void {
    this.dimensionsChange.emit(retrievedListData);
  }

  override syncListCallback(allListData?: Dimension[]): void {
    this.dimensionsChange.emit(allListData);
  }

  getGridOptions(): GridOptions {
    return {
      columnDefs: [
        {
          ...this.getIDColDef()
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
