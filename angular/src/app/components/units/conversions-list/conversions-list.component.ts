import { CommonModule } from '@angular/common';
import { Component, Input, OnDestroy, OnInit } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatGridListModule } from '@angular/material/grid-list';
import { AgGridAngular } from 'ag-grid-angular';
import { EditableListButtonsComponent } from '../../base/editable-list-buttons/editable-list-buttons.component';
import { BaseEditableListComponent } from '../../base/base-editable-list.component';
import { Conversion, UOM } from '../../../models';
import { GridOptions, ValueFormatterParams, ValueGetterParams } from 'ag-grid-community';
import { HttpService } from '../../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { MatDialog } from '@angular/material/dialog';
import { BreakpointObserver } from '@angular/cdk/layout';
import { Observable, Subscription } from 'rxjs';
import { AutocompleteEditorComponent } from '../../partials/autocomplete-editor.component';

@Component({
  selector: 'app-conversions-list',
  standalone: true,
  imports: [CommonModule, AgGridAngular, MatGridListModule, MatButtonModule, EditableListButtonsComponent],
  templateUrl: './conversions-list.component.html',
  styleUrl: './conversions-list.component.scss'
})
export class ConversionsListComponent extends BaseEditableListComponent<Conversion> implements OnInit, OnDestroy {

  override itemNameSingular: string = 'conversion';
  override itemNamePlural: string = 'conversions';
  override hasUpdateable: boolean = false;
  override listData: Conversion[];

  override httpGet = this.httpService.getConversions.bind(this.httpService); 
  override httpSave = this.httpService.saveConversions.bind(this.httpService); 
  override httpDelete = this.httpService.deleteConversions.bind(this.httpService);

  public uoms: UOM[];
  public uomMap: Map<number, string>;
  @Input() uom$: Observable<UOM[]>;
  private uomsSubscription: Subscription;

  constructor(private httpService: HttpService, toastr: ToastrService, dialog: MatDialog, breakpointObserver: BreakpointObserver) {
    super(toastr, dialog, breakpointObserver);
  }

  ngOnInit(): void {
    this.getListData();

    this.uomsSubscription = this.uom$.subscribe((uoms: UOM[]) => {
      this.uoms = uoms;
      this.uomMap = new Map( uoms.map(uom => [uom.id, uom.name]) );
    });
  }

  override getGridOptions(): GridOptions {
    return {
      columnDefs: [
        {
          ...this.getDefaultIDColDef()
        },
        {
          headerName: 'From Unit',
          field: 'fromUomId',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: AutocompleteEditorComponent,
          cellEditorParams: {
            getOptions: () => this.uoms,
            multiple: false,
            getKey: (option: any) => option.id,
            getDisp: (option: any) => option.name,
            getGroup: (option: any) => option.dimension.name
          },
          filterValueGetter: (params: ValueGetterParams) => {
            return this.uomMap?.get(params.data.uomId) ?? '';
          },
          valueFormatter: (params: ValueFormatterParams) => {
            return this.uomMap?.get(params.value) ?? '';
          }
        },
        {
          headerName: 'To Unit',
          field: 'toUomId',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: AutocompleteEditorComponent,
          cellEditorParams: {
            getOptions: () => this.uoms,
            multiple: false,
            getKey: (option: any) => option.id,
            getDisp: (option: any) => option.name,
            getGroup: (option: any) => option.dimension.name
          },
          filterValueGetter: (params: ValueGetterParams) => {
            return this.uomMap?.get(params.data.uomId) ?? '';
          },
          valueFormatter: (params: ValueFormatterParams) => {
            return this.uomMap?.get(params.value) ?? '';
          }
        },
        {
          headerName: 'Expression',
          field: 'expression',
          editable: true,
          cellEditor: 'agLargeTextCellEditor',
          cellEditorPopup: true,
          flex: 2
        }
      ],
      ...this.getDefaultGridParameters()
    } as GridOptions;
  }

  override ngOnDestroy(): void {
      if(this.uomsSubscription) this.uomsSubscription.unsubscribe();
  }

}
