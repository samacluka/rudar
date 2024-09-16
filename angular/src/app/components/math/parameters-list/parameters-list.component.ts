import { CommonModule } from '@angular/common';
import { ChangeDetectorRef, Component, EventEmitter, Input, OnInit, Output } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatGridListModule } from '@angular/material/grid-list';
import { AgGridAngular } from 'ag-grid-angular';
import { DATA_TYPE, DataType, Parameter, UOM } from '../../../models';
import { GridOptions, ValueFormatterParams, CellClassParams, EditableCallbackParams } from 'ag-grid-community';
import { MatDialog } from '@angular/material/dialog';
import { Observable, Subscription } from 'rxjs';
import { HttpService } from '../../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { AgSelectComponent } from '../../partials/ag-select/ag-select.component';
import { variableNameValueSetter, variableNameCellStyles, duplicityCheck } from '../math.util';
import { AgAutocompleteComponent } from '../../partials/ag-autocomplete/ag-autocomplete.component';
import { BaseEditableListComponent } from '../../base/base-editable-list.component';
import { EditableListButtonsComponent } from '../../base/editable-list-buttons/editable-list-buttons.component';

@Component({
  selector: 'app-parameters-list',
  standalone: true,
  imports: [CommonModule, AgGridAngular, MatGridListModule, MatButtonModule, EditableListButtonsComponent],
  templateUrl: './parameters-list.component.html',
  styleUrl: './parameters-list.component.scss'
})
export class ParametersListComponent extends BaseEditableListComponent<Parameter> implements OnInit {

  override itemNamePlural: string = 'parameters';
  override itemNameSingular: string = 'parameter';
  override hasOrderNumber: boolean = true;
  override listData: Parameter[] = [];

  @Input() uoms: UOM[];
  @Input() uomMap: Map<number, string>;
  @Input() dataTypes: DataType[];
  @Input() dataTypeMap: Map<number, string>;

  @Input()
  get parameters(): Parameter[] {
    return this.listData;
  }
  set parameters(parameters: Parameter[]) {
    this.listData = parameters;
    this.initListDataOrderMap();
    this.parametersChange.emit(parameters);
  }
  @Output() parametersChange: EventEmitter<Parameter[]> = new EventEmitter<Parameter[]>();

  hasDuplicates: boolean;
  duplicates: string[];
  @Input() duplicate$: Observable<string[]>;
  duplicatesSubscription: Subscription;

  override httpSave = this.httpService.saveParameters.bind(this.httpService);
  override httpDelete = this.httpService.deleteParameters.bind(this.httpService);

  constructor(private httpService: HttpService, private cdr: ChangeDetectorRef, toastr: ToastrService, dialog: MatDialog) {
    super(toastr, dialog);
  }

  ngOnInit(): void {
    this.duplicatesSubscription = this.duplicate$.subscribe((duplicates: string[]) => {
      duplicityCheck(duplicates, this);
    });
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
          editable: (params: EditableCallbackParams) => params.data.updatable || params.data.id < 0,
          cellEditor: 'agTextCellEditor',
          valueSetter: (params) => variableNameValueSetter(params, this),
          cellStyle: (params: CellClassParams) => variableNameCellStyles(params, this.duplicates)
        },
        {
          headerName: 'Display Name',
          field: 'displayName',
          filter: 'agTextColumnFilter',
          editable: (params: EditableCallbackParams) => params.data.updatable || params.data.id < 0,
          cellEditor: 'agTextCellEditor'
        },
        {
          headerName: 'Short Description',
          headerTooltip: 'This will be used in prompting the LLM to better describe the desired parameter.',
          field: 'shortDescription',
          filter: 'agTextColumnFilter',
          editable: (params: EditableCallbackParams) => params.data.updatable || params.data.id < 0,
          cellEditor: 'agTextCellEditor',
          flex: 2
        },
        {
          headerName: 'Data Type',
          field: 'dataTypeId',
          editable: (params: EditableCallbackParams) => params.data.updatable || params.data.id < 0,
          cellEditor: AgSelectComponent,
          cellEditorParams: {
            getOptions: () => this.dataTypes,
            that: this,
            multiple: false,
            keyField: 'id',
            dispField: 'name'
          },
          valueFormatter: (params: ValueFormatterParams) => {
            return this.dataTypeMap?.get(params.value) ?? '';
          }
        },
        {
          headerName: 'UOM',
          field: 'uomId',
          editable: (params) => {
            return (params.data.updatable || params.data.id < 0)
            && (params.data.dataTypeId === DATA_TYPE.NUMBER || params.data.dataTypeId === DATA_TYPE.STRING)
          },
          cellEditor: AgAutocompleteComponent,
          cellEditorParams: {
            getOptions: () => this.uoms,
            that: this,
            multiple: false,
            keyField: 'id',
            dispField: 'name',
            groupField: 'dimension.name'
          },
          valueFormatter: (params: ValueFormatterParams) => {
            if(params.data.dataTypeId === DATA_TYPE.BOOLEAN || params.data.dataTypeId === DATA_TYPE.DATE){
              return 'N/A';
            }
            return this.uomMap?.get(params.value) ?? '';
          },
          flex: 2
        }
      ],
      ...this.getDefaultGridParameters()
    } as GridOptions;
  }

  override ngOnDestroy(): void {
    super.ngOnDestroy();
    if(this.duplicatesSubscription) this.duplicatesSubscription.unsubscribe();
  }
}
