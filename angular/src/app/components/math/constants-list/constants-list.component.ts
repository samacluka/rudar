import { CommonModule } from '@angular/common';
import { ChangeDetectorRef, Component, EventEmitter, Input, OnInit, Output } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatGridListModule } from '@angular/material/grid-list';
import { AgGridAngular } from 'ag-grid-angular';
import { GridOptions, ValueFormatterParams, CellClassParams, ValueGetterParams, CellValueChangedEvent } from 'ag-grid-community';
import { Constant, UOM } from '../../../models';
import { MatDialog } from '@angular/material/dialog';
import { Observable, Subscription } from 'rxjs';
import { ToastrService } from 'ngx-toastr';
import { variableNameValueSetter, variableNameCellStyles, duplicityCheck } from '../math.util';
import { AgAutocompleteComponent } from '../../partials/ag-autocomplete/ag-autocomplete.component';
import { BaseEditableListComponent } from '../../base/base-editable-list.component';
import { EditableListButtonsComponent } from '../../base/editable-list-buttons/editable-list-buttons.component';
import { HttpService } from '../../../services/http.service';
import { BreakpointObserver } from '@angular/cdk/layout';

@Component({
  selector: 'app-constants-list',
  standalone: true,
  imports: [CommonModule, AgGridAngular, MatGridListModule, MatButtonModule, EditableListButtonsComponent],
  templateUrl: './constants-list.component.html',
  styleUrl: './constants-list.component.scss'
})
export class ConstantsListComponent extends BaseEditableListComponent<Constant> implements OnInit {

  override itemNamePlural: string = 'constants';
  override itemNameSingular: string = 'constant';
  override hasOrderNumber: boolean = true;
  override hasUpdateable: boolean = false;
  @Input() override listData: Constant[] = [];

  @Input() uoms: UOM[];
  @Input() uomMap: Map<number, string>;

  @Output() variableNameChange: EventEmitter<string[]> = new EventEmitter<string[]>();

  hasDuplicates: boolean;
  duplicates: string[];
  @Input() duplicate$: Observable<string[]>;
  duplicatesSubscription: Subscription;

  override httpSave = this.httpService.saveConstants.bind(this.httpService);
  override httpDelete = this.httpService.deleteConstants.bind(this.httpService);

  // DO NOT REMOVE: cdr here is necessary for math.util.ts
  constructor(private httpService: HttpService, private cdr: ChangeDetectorRef, toastr: ToastrService, dialog: MatDialog, breakpointObserver: BreakpointObserver) {
    super(toastr, dialog, breakpointObserver);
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
          headerName: 'Variable Name',
          field: 'variableName',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: 'agTextCellEditor',
          valueSetter: params => variableNameValueSetter(params, this),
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
          headerName: 'UOM',
          field: 'uomId',
          filter: 'agTextColumnFilter',
          editable: true,
          cellEditor: AgAutocompleteComponent,
          cellEditorParams: {
            getOptions: () => this.uoms,
            that: this,
            multiple: false,
            keyField: 'id',
            dispField: 'name',
            groupField: 'dimension.name'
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

  private emitVariableNames(): void {
    let variableNames: string[] = [];
    this.gridApi.forEachNode((node, i) => variableNames.push(node.data.variableName));
    this.variableNameChange.emit(variableNames);
  }

  override preInsertDuplicateRowCallback(newRow: Constant, index: number): Constant {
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
