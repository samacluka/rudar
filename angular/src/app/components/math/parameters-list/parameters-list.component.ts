import { CommonModule } from '@angular/common';
import {  ChangeDetectorRef, Component, EventEmitter, Input, OnInit, Output } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatGridListModule } from '@angular/material/grid-list';
import { AgGridAngular } from 'ag-grid-angular';
import { DATA_TYPE, DataType, Dimension, Parameter, UOM } from '../../../models';
import { GridOptions, ValueFormatterParams, CellClassParams, ValueSetterParams, ValueGetterParams, CellValueChangedEvent } from 'ag-grid-community';
import { MatDialog } from '@angular/material/dialog';
import { Observable, Subscription } from 'rxjs';
import { HttpService } from '../../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { AgSelectComponent } from '../../partials/ag-select/ag-select.component';
import { variableNameValueSetter, variableNameCellStyles, duplicityCheck } from '../math.util';
import { AgAutocompleteComponent } from '../../partials/ag-autocomplete/ag-autocomplete.component';
import { BaseEditableListComponent } from '../../base/base-editable-list.component';
import { EditableListButtonsComponent } from '../../base/editable-list-buttons/editable-list-buttons.component';
import { BreakpointObserver } from '@angular/cdk/layout';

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
  override hasUpdateable: boolean = true;
  @Input() override listData: Parameter[] = [];

  @Input() uoms: UOM[];
  @Input() uomMap: Map<number, string>;
  @Input() dataTypes: DataType[];
  @Input() dataTypeMap: Map<number, string>;

  @Output() variableNameChange: EventEmitter<string[]> = new EventEmitter<string[]>();

  hasDuplicates: boolean;
  duplicates: string[];
  @Input() duplicate$: Observable<string[]>;
  duplicatesSubscription: Subscription;

  override httpSave = this.httpService.saveParameters.bind(this.httpService);
  override httpDelete = this.httpService.deleteParameters.bind(this.httpService);

  dimensionsLoaded: boolean = false;
  dimensions: Dimension[];
  dimensionsMap: Map<number, Dimension>;
  httpGetDimensionsSubscription: Subscription;

  // DO NOT REMOVE: cdr here is necessary for math.util.ts
  constructor(private httpService: HttpService, private cdr: ChangeDetectorRef, toastr: ToastrService, dialog: MatDialog, breakpointObserver: BreakpointObserver) {
    super(toastr, dialog, breakpointObserver);
  }

  ngOnInit(): void {
    this.duplicatesSubscription = this.duplicate$.subscribe((duplicates: string[]) => {
      duplicityCheck(duplicates, this);
    });

    this.httpGetDimensionsSubscription = this.httpService.getDimensions().subscribe((dimensions: Dimension[]) => {
      this.dimensions = dimensions;
      this.dimensionsMap = new Map( dimensions.map(d => [d.id, d]) );
      setTimeout(() => this.dimensionsLoaded = true);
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
          valueSetter: (params) => variableNameValueSetter(params, this),
          cellStyle: (params: CellClassParams) => variableNameCellStyles(params, this.duplicates)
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
          cellEditor: AgSelectComponent,
          cellEditorParams: {
            getOptions: () => this.dataTypes,
            that: this,
            multiple: false,
            keyField: 'id',
            dispField: 'name'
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
          headerName: 'UOM / Dimension',
          filter: 'agTextColumnFilter',
          editable: (params) => {
            return (params.data.updatable || params.data.id < 0)
            && (params.data.dataTypeId === DATA_TYPE.NUMBER || params.data.dataTypeId === DATA_TYPE.STRING)
          },
          cellEditor: AgAutocompleteComponent,
          cellEditorParams: (params) => {
            if(params.data.dataTypeId === DATA_TYPE.NUMBER){
              return {
                getOptions: () => this.uoms,
                that: this,
                multiple: false,
                keyField: 'id',
                dispField: 'name',
                groupField: 'dimension.name'
              };
            } else if(params.data.dataTypeId === DATA_TYPE.STRING) {
              return {
                getOptions: () => this.dimensions,
                that: this,
                multiple: false,
                keyField: 'id',
                dispField: 'name'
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
            return null;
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

  private emitVariableNames(): void {
    let variableNames: string[] = [];
    this.gridApi.forEachNode((node, i) => {
      if(!node.data.dataTypeId || node.data.dataTypeId === DATA_TYPE.NUMBER){
        variableNames.push(node.data.variableName);
      }
    });
    this.variableNameChange.emit(variableNames);
  }

  override preInsertDuplicateRowCallback(newRow: Parameter, index: number): Parameter {
    newRow.variableName = null;
    return newRow;
  }

  override httpDeleteCallback(): void {
    this.emitVariableNames();
  }

  override onCellValueChangedCallback(event: CellValueChangedEvent): void {
    if(event.colDef.field === 'variableName'){
      this.emitVariableNames();
    }
  }

  override ngOnDestroy(): void {
    super.ngOnDestroy();
    if(this.duplicatesSubscription) this.duplicatesSubscription.unsubscribe();
  }
}
