
import { ChangeDetectorRef, Component, OnInit } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatGridListModule } from '@angular/material/grid-list';
import { AgGridAngular } from 'ag-grid-angular';
import { DATA_TYPE, DataType, Dimension, Parameter } from '../../../models';
import { GridOptions, ValueFormatterParams, ValueSetterParams, ValueGetterParams, CellValueChangedEvent, EditableCallbackParams } from 'ag-grid-community';
import { MatDialog } from '@angular/material/dialog';
import { Subscription } from 'rxjs';
import { HttpService } from '../../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { EditableListButtonsComponent } from '../../base/editable-list-buttons/editable-list-buttons.component';
import { BreakpointObserver } from '@angular/cdk/layout';
import { BaseMathComponent } from '../base-math.component';
import { AutocompleteEditorComponent } from '../../partials/autocomplete-editor.component';

@Component({
    selector: 'app-parameters-list',
    imports: [AgGridAngular, MatGridListModule, MatButtonModule, EditableListButtonsComponent],
    templateUrl: './parameters-list.component.html',
    styleUrl: './parameters-list.component.scss'
})
export class ParametersListComponent extends BaseMathComponent<Parameter> implements OnInit {

  override itemNamePlural: string = 'parameters';
  override itemNameSingular: string = 'parameter';

  override nonProtectedFields: string[] = ['orderNumber', 'variableName', 'displayName'];
  
  dataTypes: DataType[];
  dataTypeMap: Map<number, string>;
  dataTypeMapBuilt: boolean = false;

  override httpGet = this.httpService.getParameters.bind(this.httpService);
  override httpSave = this.httpService.saveParameters.bind(this.httpService);
  override httpDelete = this.httpService.deleteParameters.bind(this.httpService);

  dimensionsLoaded: boolean = false;
  dimensions: Dimension[];
  dimensionsMap: Map<number, Dimension>;
  httpGetDimensionsSubscription: Subscription;
  httpGetDataTypesSubscription: Subscription;

  constructor(private httpService: HttpService, cdr: ChangeDetectorRef, toastr: ToastrService, dialog: MatDialog, breakpointObserver: BreakpointObserver) {
    super(cdr, toastr, dialog, breakpointObserver);
  }

  override ngOnInit(): void {
    super.ngOnInit();

    this.httpGetDimensionsSubscription = this.httpService.getDimensions().subscribe((dimensions: Dimension[]) => {
      this.dimensions = dimensions;
      this.dimensionsMap = new Map( dimensions.map(d => [d.id, d]) );
      setTimeout(() => this.dimensionsLoaded = true);
    });

    this.httpGetDataTypesSubscription = this.httpService.getDataTypes().subscribe((dataTypes: DataType[]) => {
      this.dataTypes = dataTypes ?? [];
      this.dataTypeMap = new Map( this.dataTypes.map(c => [c.id, c.name ?? '']) );
      setTimeout(() => this.dataTypeMapBuilt = true);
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
          headerTooltip: 'This will be used in prompting the LLM to better describe the desired parameter.',
          field: 'shortDescription',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agTextCellEditor',
          flex: 2
        },
        {
          headerName: 'Data Type',
          field: 'dataTypeId',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: AutocompleteEditorComponent,
          cellEditorParams: {
            getOptions: () => this.dataTypes,
            multiple: false,
            getKey: (option: any) => option.id,
            getDisp: (option: any) => option.name
          },
          filterValueGetter: (params: ValueGetterParams) => {
            switch(params.data.dataTypeId){
              case DATA_TYPE.STRING: return "String";
              case DATA_TYPE.DATE: return "Date";
              case DATA_TYPE.NUMBER: return "Number";
              case DATA_TYPE.BOOLEAN: return "Boolean";
              default: return null;
            }
          },
          valueFormatter: (params: ValueFormatterParams) => {
            return this.dataTypeMap?.get(params.value) ?? '';
          }
        },
        {
          headerName: 'Unit / Dimension',
          filter: 'agTextColumnFilter',
          field: 'DimensionOrUomId',
          editable: (params: EditableCallbackParams): boolean => {
            return params.data.dataTypeId === DATA_TYPE.NUMBER || params.data.dataTypeId === DATA_TYPE.STRING;
          },
          cellEditor: AutocompleteEditorComponent,
          cellEditorParams: (params) => {
            if(params.data.dataTypeId === DATA_TYPE.NUMBER){
              return {
                getOptions: () => this.uoms,
                that: this,
                multiple: false,
                getKey: (option: any) => option.id,
                getDisp: (option: any) => option.name,
                getGroup: (option: any) => option.dimension.name
              };
            } else if(params.data.dataTypeId === DATA_TYPE.STRING) {
              return {
                getOptions: () => this.dimensions,
                that: this,
                multiple: false,
                getKey: (option: any) => option.id,
                getDisp: (option: any) => option.name
              };
            }
            return null;
          },
          filterValueGetter: (params: ValueGetterParams) => {
            if(params.data.dataTypeId === DATA_TYPE.NUMBER){
              return this.uomMap?.get(params.data.uomId) ?? '';
            }
            else if(params.data.dataTypeId === DATA_TYPE.STRING){
              return this.dimensionsMap?.get(params.data.dimensionId)?.name ?? '';
            }
            else if(params.data.dataTypeId === DATA_TYPE.DATE || params.data.dataTypeId === DATA_TYPE.BOOLEAN){
              return 'N/A';
            }
            return '';
          },
          valueGetter: (params: ValueGetterParams) => {
            if(params.data.dataTypeId === DATA_TYPE.NUMBER){
              return params.data.uomId;
            }
            else if(params.data.dataTypeId === DATA_TYPE.STRING){
              return params.data.dimensionId;
            }
            return null;
          },
          valueSetter: (params: ValueSetterParams) => {
            if(params.data.dataTypeId === DATA_TYPE.NUMBER){
              params.data.uomId = params.newValue;
            }
            else if(params.data.dataTypeId === DATA_TYPE.STRING){
              params.data.dimensionId = params.newValue;
            }
            else {
              params.data.uomId = null;
              params.data.dimensionId = null;
            }
            return true;
          },
          valueFormatter: (params: ValueFormatterParams) => {
            if(params.data.dataTypeId === DATA_TYPE.NUMBER){
              return this.uomMap?.get(params.value) ?? '';
            }
            else if(params.data.dataTypeId === DATA_TYPE.STRING){
              return this.dimensionsMap?.get(params.value)?.name ?? '';
            }
            else if(params.data.dataTypeId === DATA_TYPE.DATE || params.data.dataTypeId === DATA_TYPE.BOOLEAN){
              return 'N/A';
            }
            return '';
          },
          flex: 2
        }
      ],
      ...this.getDefaultGridParameters()
    } as GridOptions;
  }

  override preInsertDuplicateRowCallback(newRow: Parameter, index: number): Parameter {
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
