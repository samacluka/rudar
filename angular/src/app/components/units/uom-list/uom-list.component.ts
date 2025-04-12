import { Component, EventEmitter, Input, OnInit, Output } from '@angular/core';
import { AgGridAngular } from 'ag-grid-angular';
import { MatGridListModule } from '@angular/material/grid-list';
import { MatButtonModule } from '@angular/material/button';
import { GridOptions, ValueGetterParams, ValueSetterParams, ValueFormatterParams } from 'ag-grid-community';
import { UOM, Dimension } from '../../../models';
import { HttpService } from '../../../services/http.service';
import { Observable, Subscription } from 'rxjs';
import { MatDialog } from '@angular/material/dialog';
import { ToastrService } from 'ngx-toastr';
import { CommonModule } from '@angular/common';
import { BaseEditableListComponent } from '../../base/base-editable-list.component';
import { MatIconModule } from '@angular/material/icon';
import { EditableListButtonsComponent } from '../../base/editable-list-buttons/editable-list-buttons.component';
import { BreakpointObserver } from '@angular/cdk/layout';
import { AgAutocompleteComponent } from '../../partials/ag-autocomplete/ag-autocomplete.component';

@Component({
  selector: 'app-uom-list',
  standalone: true,
  imports: [CommonModule, AgGridAngular, MatGridListModule, MatButtonModule, MatIconModule, EditableListButtonsComponent],
  templateUrl: './uom-list.component.html',
  styleUrl: './uom-list.component.scss'
})
export class UomListComponent extends BaseEditableListComponent<UOM> implements OnInit {

  @Output() uomsChange: EventEmitter<UOM[]> = new EventEmitter<UOM[]>();

  override itemNameSingular: string = 'unit';
  override itemNamePlural: string = 'units';
  override hasUpdateable: boolean = false;
  override listData: UOM[];

  public dimensions: Dimension[];
  @Input() dimension$: Observable<Dimension[]>;
  private dimensionsSubscription: Subscription;

  override httpGet = this.httpService.getUOMs.bind(this.httpService); 
  override httpSave = this.httpService.saveUOMs.bind(this.httpService); 
  override httpDelete = this.httpService.deleteUOMs.bind(this.httpService);

  constructor(private httpService: HttpService, toastr: ToastrService, dialog: MatDialog, breakpointObserver: BreakpointObserver) {
    super(toastr, dialog, breakpointObserver);
  }

  ngOnInit(): void {
    super.getListData();
    this.dimensionsSubscription = this.dimension$.subscribe((dimensions: Dimension[]) => {
      this.dimensions = dimensions;
    });
  }

  override httpGetCallback(retrievedListData?: UOM[]): void {
    this.uomsChange.emit(retrievedListData);
  }

  override httpSaveCallback(oldRowsToSave: UOM[], newSavedRows: UOM[]): void {
    this.uomsChange.emit([...this.listData, ...newSavedRows]);
  }

  override httpDeleteCallback(deleted: UOM[]): void {
    const deletedIds = new Set(deleted.map(pg => pg.id));
    const uoms = this.listData.filter(pg => !deletedIds.has(pg.id));
    this.uomsChange.emit(uoms);
  }

  override syncListDataCallback(allListData?: UOM[]): void {
    this.uomsChange.emit(allListData);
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
          field: 'dimension',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: AgAutocompleteComponent,
          cellEditorParams: {
            getOptions: () => this.dimensions,
            that: this,
            multiple: false,
            dispField: 'name'
          },
          filterValueGetter: (params: ValueGetterParams) => {
            return params.data.dimension?.name;
          },
          valueGetter: (params: ValueGetterParams) => {
            return params.data.dimension;
          },
          valueSetter: (params: ValueSetterParams) => {
            params.data.dimension = params.newValue;
            return params.newValue !== params.oldValue;
          },
          valueFormatter: (params: ValueFormatterParams) => {
            return params.data.dimension?.name;
          }
        }
      ],
      ...this.getDefaultGridParameters()
    } as GridOptions;
  }

  override ngOnDestroy(): void {
    super.ngOnDestroy();
    if(this.dimensionsSubscription) this.dimensionsSubscription.unsubscribe();
  }

}
