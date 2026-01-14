import { Component, Input } from '@angular/core';
import { MatIconModule } from '@angular/material/icon';
import { Evaluation, Expression } from '../../../../models';
import { MatTooltipModule } from '@angular/material/tooltip';
import { MatButtonModule } from '@angular/material/button';
import { GetRowIdParams, GridOptions, ValueGetterParams, ValueSetterParams } from 'ag-grid-community';
import { AgGridModule } from 'ag-grid-angular';
import { ActionsCellComponent } from './actions-cell.component';
import { ModelUtil } from '../../../../utils/model-util';
import { GeneralUtil } from '../../../../utils/general-util';

@Component({
    selector: 'app-evaluations-table',
    imports: [MatButtonModule, MatIconModule, MatTooltipModule, AgGridModule],
    templateUrl: './evaluations-table.component.html',
    styleUrl: './evaluations-table.component.scss'
})
export class EvaluationsTableComponent {

  @Input() evaluations: Map<number, Evaluation>;
  @Input() variables: Map<string, any>;
  @Input() expressions: Expression[];
  @Input() dataTypeMap: Map<number, string>;
  @Input() isSmallScreen: boolean;

  constructor(){}

  populate(expression: Expression): string {
    let exp: string = expression.expression;
    const foundVariables = this.getVariables(exp);

    for (const variable of foundVariables) {
      let value = this.variables.get(variable);
      if (value !== undefined) {
        if(value instanceof Number) {
          value = GeneralUtil.roundToPrecision(Number(value));
        }
        exp = exp.replace(new RegExp(`\\$${variable}`, 'g'), value);
      }
    }

    return exp;
  }

  getVariables(expression: string): string[] {
      const pattern = /\$([a-zA-Z0-9_]+)/g;
      const matches = expression.match(pattern);
      const variables = matches ? matches.map(match => match.slice(1)) : [];
      return variables.filter(s => !!s.length).sort((a, b) => b.length - a.length);
  }

  getGridOptions(): GridOptions {
    return {
      columnDefs: [
        {
          headerName: 'Name',
          field: 'displayName',
          filter: 'agTextColumnFilter',
          minWidth: 125
        },
        {
          headerName: 'Expression',
          filter: 'agTextColumnFilter',
          flex: 5,
          minWidth: 300,
          wrapText: true,
          autoHeight: true,
          cellRenderer: (params: ValueGetterParams) => {
            const originalExpression = params.data.expression;
            const populatedExpression = this.populate(params.data as Expression);
            return `${originalExpression}<hr style="border: none; border-top: 1px solid #ccc; margin: 2px 0;">${populatedExpression}`;
          }
        },
        {
          headerName: 'Value',
          filter: 'agTextColumnFilter',
          editable: (params) => (this.evaluations?.get(params.data.id) ?? null) !== null,
          cellEditor: 'agTextCellEditor',
          minWidth: 125,
          type: 'rightAligned',
          valueGetter: (params: ValueGetterParams) => {
            const evaluation = this.evaluations?.get(params.data.id);
            return ModelUtil.getValueFromDataType(evaluation) ?? '';
          },
          filterValueGetter: (params: ValueGetterParams) => {
            const evaluation = this.evaluations?.get(params.data.id);
            const value = ModelUtil.getValueFromDataType(evaluation) ?? '';
            const dataType = this.dataTypeMap?.get(params.data.dataTypeId) ?? '';
            return `${dataType} ${value}`;
          },
          cellRenderer: (params: ValueGetterParams) => {
            const evaluation = this.evaluations?.get(params.data.id);
            const value = ModelUtil.formatValueFromDataType(evaluation) ?? '';
            const dataType = this.dataTypeMap?.get(params.data.dataTypeId) ?? '';
            return `Type:  ${dataType}<hr style="border: none; border-top: 1px solid #ccc; margin: 2px 0;">${value}`;
          },
          valueSetter: (params: ValueSetterParams) => {
            const evaluation = this.evaluations?.get(params.data.id);
            ModelUtil.setValueFromDataType(evaluation, params.newValue);
            this.evaluations.set(params.data.id, evaluation);
            return params.newValue !== params.oldValue;
          }
        },
        {
          headerName: 'Actions',
          minWidth: 100,
          type: 'rightAligned',
          wrapText: true,
          autoHeight: true,
          cellRenderer: ActionsCellComponent,
          cellRendererParams: { "that": this }
        }
      ],
      defaultColDef: { flex: 1, suppressMovable: this.isSmallScreen },
      getRowId: (params: GetRowIdParams): string => `${params.data.id}`,
      suppressRowTransform: true
    } as GridOptions;
  }

}
