import { Component, Input } from '@angular/core';
import { MatIconModule } from '@angular/material/icon';
import { Evaluation, Expression, Report } from '../../../../models';
import { MatTooltipModule } from '@angular/material/tooltip';
import { MatButtonModule } from '@angular/material/button';
import { GetRowIdParams, GridOptions, ValueFormatterParams, ValueGetterParams, ValueSetterParams } from 'ag-grid-community';
import { AgGridModule } from 'ag-grid-angular';
import { ActionsCellComponent } from './actions-cell.component';

@Component({
  selector: 'app-evaluations-table',
  standalone: true,
  imports: [MatButtonModule, MatIconModule, MatTooltipModule, AgGridModule],
  templateUrl: './evaluations-table.component.html',
  styleUrl: './evaluations-table.component.scss'
})
export class EvaluationsTableComponent {

  @Input() evaluations: Map<number, Evaluation>;
  @Input() variables: Map<string, number>;
  @Input() expressions: Expression[];
  @Input() isSmallScreen: boolean;

  constructor(){}

  populate(expression: Expression): string {
    let exp: string = expression.expression;
    const foundVariables = this.getVariables(exp);

    for (const variable of foundVariables) {
      const value = this.variables.get(variable);
      if (value !== undefined) {
        exp = exp.replace(new RegExp(`\\$${variable}`, 'g'), this.roundToPrecision(value));
      }
    }

    return exp;
  }

  getVariables(expression: string): string[] {
      const pattern = /\$([a-zA-Z0-9_]+)/g;
      const matches = expression.match(pattern);
      return matches ? matches.map(match => match.slice(1)) : [];
  }

  roundToPrecision(value: number, precision: number = 4, base: number = 10): string {
    const numerator: number = value * Math.pow(base, precision);
    const denominator: number = Math.pow(base, precision);
    value = Math.round(numerator) / denominator;
    return value.toFixed(precision);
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
          filter: 'agNumberColumnFilter',
          editable: (params) => (this.evaluations?.get(params.data.id) ?? null) !== null,
          cellEditor: 'agNumberCellEditor',
          minWidth: 125,
          type: 'rightAligned',
          valueGetter: (params: ValueGetterParams) => {
            return this.evaluations?.get(params.data.id)?.value;
          },
          valueFormatter: (params: ValueFormatterParams) => {
            const base: number = 10;
            const precision: number = 4;
            const numerator: number = params.value * Math.pow(base, precision);
            const denominator: number = Math.pow(base, precision);
            const value: number = Math.round(numerator) / denominator;
            return value.toFixed(precision);
          },
          valueSetter: (params: ValueSetterParams) => {
            const evaluation = this.evaluations?.get(params.data.id);
            evaluation.value = params.newValue;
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
