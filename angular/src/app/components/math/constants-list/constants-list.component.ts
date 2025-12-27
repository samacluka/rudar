import { CommonModule } from '@angular/common';
import { ChangeDetectorRef, Component, OnInit } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatGridListModule } from '@angular/material/grid-list';
import { AgGridAngular } from 'ag-grid-angular';
import { GridOptions, ValueFormatterParams, ValueGetterParams, CellValueChangedEvent } from 'ag-grid-community';
import { Constant } from '../../../models';
import { MatDialog } from '@angular/material/dialog';
import { ToastrService } from 'ngx-toastr';
import { EditableListButtonsComponent } from '../../base/editable-list-buttons/editable-list-buttons.component';
import { HttpService } from '../../../services/http.service';
import { BreakpointObserver } from '@angular/cdk/layout';
import { BaseMathComponent } from '../base-math.component';
import { AutocompleteEditorComponent } from '../../partials/autocomplete-editor.component';

@Component({
  selector: 'app-constants-list',
  standalone: true,
  imports: [CommonModule, AgGridAngular, MatGridListModule, MatButtonModule, EditableListButtonsComponent],
  templateUrl: './constants-list.component.html',
  styleUrl: './constants-list.component.scss'
})
export class ConstantsListComponent extends BaseMathComponent<Constant> implements OnInit {

  override itemNamePlural: string = 'constants';
  override itemNameSingular: string = 'constant';
  override hasUpdateable: boolean = false;
  override listData: Constant[] = [];

  override httpGet = this.httpService.getConstants.bind(this.httpService);
  override httpSave = this.httpService.saveConstants.bind(this.httpService);
  override httpDelete = this.httpService.deleteConstants.bind(this.httpService);

  constructor(private httpService: HttpService, cdr: ChangeDetectorRef, toastr: ToastrService, dialog: MatDialog, breakpointObserver: BreakpointObserver) {
    super(cdr, toastr, dialog, breakpointObserver);
  }

  override ngOnInit(): void {
    super.ngOnInit();    
  }

  getGridOptions(): GridOptions {
    return {
      columnDefs: [
        {
          ...this.getDefaultOrderNumberColDef()
        },
        {
          colId: 'variableNames',
          headerName: 'Variable Name',
          field: 'variableName',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agTextCellEditor',
          valueSetter: this.variableNameValueSetter.bind(this),
          cellStyle: this.variableNameCellStyles.bind(this)
        },
        {
          headerName: 'Display Name',
          field: 'displayName',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agTextCellEditor'
        },
        {
          headerName: 'Short Description',
          field: 'shortDescription',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agTextCellEditor',
          flex: 2
        },
        {
          headerName: 'Value',
          field: 'value',
          filter: 'agNumberColumnFilter',
          editable: true,
          cellEditor: 'agNumberCellEditor',
          type: 'rightAligned'
        },
        {
          headerName: 'Unit',
          field: 'uomId',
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
          },
          flex: 2
        }
      ],
      ...this.getDefaultGridParameters()
    } as GridOptions;
  }

  override preInsertDuplicateRowCallback(newRow: Constant, index: number): Constant {
    newRow.variableName = null;
    return newRow;
  }

  override httpGetCallback = (): void => this.emitVariableNames();
  override httpDeleteCallback = (): void => this.emitVariableNames();

  override onCellValueChangedCallback(event: CellValueChangedEvent): void {
      if(event.colDef.field === 'variableName'){
        this.emitVariableNames();
      }
  }

  override ngOnDestroy(): void {
    super.ngOnDestroy();
  }

}
