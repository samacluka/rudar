import { Component, Input, OnInit } from '@angular/core';
import { AgGridAngular } from 'ag-grid-angular';
import { MatGridListModule } from '@angular/material/grid-list';
import { MatButtonModule } from '@angular/material/button';
import { GridOptions, ValueFormatterParams } from 'ag-grid-community';
import { UOM, Dimension } from '../../../models';
import { HttpService } from '../../../services/http.service';
import { Observable, Subscription } from 'rxjs';
import { MatDialog } from '@angular/material/dialog';
import { ToastrService } from 'ngx-toastr';
import { CommonModule } from '@angular/common';
import { AgSelectComponent } from '../../partials/ag-select/ag-select.component';
import { BaseEditableListComponent } from '../../base/base-editable-list.component';
import { MatIconModule } from '@angular/material/icon';
import { EditableListButtonsComponent } from '../../base/editable-list-buttons/editable-list-buttons.component';

@Component({
  selector: 'app-uom-list',
  standalone: true,
  imports: [CommonModule, AgGridAngular, MatGridListModule, MatButtonModule, MatIconModule, EditableListButtonsComponent],
  templateUrl: './uom-list.component.html',
  styleUrl: './uom-list.component.scss'
})
export class UomListComponent extends BaseEditableListComponent<UOM> implements OnInit {

  override itemNameSingular: string = 'unit';
  override itemNamePlural: string = 'units';
  override hasOrderNumber: boolean = true;
  override listData: UOM[];

  public dimensions: Dimension[];
  public dimensionsMap: Map<number, string>;

  @Input() dimension$: Observable<Dimension[]>;

  private dimensionsSubscription: Subscription;

  override httpGet = this.httpService.getUOMs.bind(this.httpService); 
  override httpSave = this.httpService.saveUOMs.bind(this.httpService); 
  override httpDelete = this.httpService.deleteUOMs.bind(this.httpService);

  constructor(private httpService: HttpService, toastr: ToastrService, dialog: MatDialog) {
    super(toastr, dialog);
  }

  ngOnInit(): void {
    super.getListData();
    this.dimensionsSubscription = this.dimension$.subscribe((dimensions: Dimension[]) => {
      this.dimensions = dimensions;
      this.dimensionsMap = new Map( dimensions?.map(c => [c.id, c.name ?? '']) );
    });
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
          cellEditor: 'agTextCellEditor',
          flex: 1
        },
        {
          headerName: 'Symbol',
          field: 'symbol',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agTextCellEditor',
          flex: 1
        },
        {
          headerName: 'UOM Dimension',
          field: 'dimensionId',
          editable: true,
          cellEditor: AgSelectComponent,
          cellEditorParams: {
            getOptions: () => this.dimensions,
            that: this,
            multiple: false,
            keyField: 'id',
            dispField: 'name'
          },
          valueFormatter: (params: ValueFormatterParams) => {
            return this.dimensionsMap?.get(params.value) ?? '';
          }
        }
      ],
      ...this.getDefaultGridParameters()
    } as GridOptions;
  }

  ngOnDestroy(): void {
    if(this.dimensionsSubscription) this.dimensionsSubscription.unsubscribe();
  }

}
