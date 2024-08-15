import { CommonModule } from '@angular/common';
import { Component, Inject, OnInit } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MAT_DIALOG_DATA, MatDialogModule, MatDialogRef } from '@angular/material/dialog';
import { HttpService } from '../../../../services/http.service';
import { Evaluation, Expression } from '../../../../models';
import { finalize, Subscription } from 'rxjs';
import { GridApi, IRowNode, GridOptions } from 'ag-grid-community';
import { getGridOptions } from './test-expressions.util';
import { MatIconModule } from '@angular/material/icon';
import { MatGridListModule } from '@angular/material/grid-list';
import { AgGridAngular } from 'ag-grid-angular';

@Component({
  selector: 'app-test-expressions-dialog',
  standalone: true,
  imports: [CommonModule, MatDialogModule, MatButtonModule, MatIconModule, MatGridListModule, AgGridAngular],
  templateUrl: './test-expressions-dialog.component.html',
  styleUrl: './test-expressions-dialog.component.scss'
})
export class TestExpressionsDialogComponent implements OnInit {

  uomMap: Map<number, string>;

  constantsApi: GridApi;
  constantsGridOptions: GridOptions;

  parametersApi: GridApi;
  parametersGridOptions: GridOptions;

  expressionsApi: GridApi;
  expressionsGridOptions: GridOptions;

  httpTestExpressionsSubscription: Subscription;

  constructor(public httpService: HttpService, public dialogRef: MatDialogRef<TestExpressionsDialogComponent>, @Inject(MAT_DIALOG_DATA) public data: any) { }

  ngOnInit(): void {
      this.uomMap = this.data.uomMap;
      this.constantsGridOptions = getGridOptions(this, 'constantsApi');
      this.parametersGridOptions = getGridOptions(this, 'parametersApi');
      this.expressionsGridOptions = getGridOptions(this, 'expressionsApi');
  }

  runTests(){
    let availableVariables: {[key: string]: number} = {};
    let expressionsMap: {[key: string]: Expression} = {};

    this.constantsApi?.forEachNode((rowNode: IRowNode) => availableVariables[rowNode.data.variableName] = rowNode.data.value);
    this.parametersApi?.forEachNode((rowNode: IRowNode) => availableVariables[rowNode.data.variableName] = rowNode.data.value);
    this.expressionsApi?.forEachNode((rowNode: IRowNode) => expressionsMap[rowNode.data.variableName] = {...rowNode.data} as Expression);
    
    this.httpTestExpressionsSubscription = this.httpService.testExpressions(availableVariables, expressionsMap)
    .pipe(finalize(() => { this.expressionsApi?.refreshCells({ force: true, columns: ['values'] }) }))
    .subscribe((evaluationsMap: {[key: string]: Evaluation}) => {
      this.expressionsApi?.forEachNode((rowNode: IRowNode) => {
        rowNode.data.evaluation = evaluationsMap[rowNode.data.id];
      });
    });
  }

  closeDialog(){
    this.data.that.dialogRef.close();
  }

  ngOnDestroy(){
    if(this.httpTestExpressionsSubscription) this.httpTestExpressionsSubscription.unsubscribe();
  }

}
