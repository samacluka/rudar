import { CommonModule } from '@angular/common';
import { Component } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatDialog } from '@angular/material/dialog';
import { MatIconModule } from '@angular/material/icon';
import { ColDef, IRowNode, RefreshCellsParams, RowDragEndEvent } from 'ag-grid-community';
import { ToastrService } from 'ngx-toastr';
import { CanComponentDeactivate } from '../../guards/is-dirty.guard';
import { BreakpointObserver } from '@angular/cdk/layout';
import { BaseEditableListComponent } from './base-editable-list.component';

@Component({
    template: '',
    standalone: true,
    imports: [CommonModule, MatButtonModule, MatIconModule]
})
export abstract class BaseEditableListOrderNumberComponent<T extends { id: number, orderNumber: number }> extends BaseEditableListComponent<T> implements CanComponentDeactivate {

  private listDataOrderMap: Map<number, number>;

  constructor(toastr: ToastrService, dialog: MatDialog, breakpointObserver: BreakpointObserver) {
    super(toastr, dialog, breakpointObserver);
  }

  override getListData(){
    if(!this.httpGet) return;
    this.httpGetSubscription = this.httpGet().subscribe((newListData: T[]) => {
      this.listData = newListData.sort((a: T, b: T) => a.orderNumber - b.orderNumber);
      this.initListDataOrderMap();
      if(this.httpGetCallback) this.httpGetCallback(newListData);
    });
  }

  initListDataOrderMap(): void {
    if(!this.listData) return;
    this.listDataOrderMap = new Map( this.listData.map((ld: T, i: number) => [ld.id, i]) );
  }

  reIndexListDataOrderMap(): T[] {
    if(!this.listDataOrderMap){
      this.initListDataOrderMap();
      return this.listData;
    }
    
    let listData: T[] = [];
    let modified: IRowNode[] = [];
    this.gridApi.forEachNode((node: IRowNode, index: number) => {
      if(this.listDataOrderMap.get(node.data.id) !== node.rowIndex) {
        this.setRowAsDirty({...node.data} as T, {...node.data, orderNumber: index+1} as T);
        node.setDataValue('order_number', index+1);
        this.listDataOrderMap.set(node.data.id, index);
        modified.push(node);
      }
      listData.push(node.data);
    });
    
    this.gridApi.refreshCells({rowNodes: modified, columns: ['order_number'], force: true, suppressFlash: true} as RefreshCellsParams);

    this.listData = listData;
    if(this.syncListDataCallback) this.syncListDataCallback(listData);
    return listData;
  }

  override syncListData(): T[] {
    let listData: T[] = [];
    this.gridApi.forEachNode((node: IRowNode, index: number) => {
      node.setDataValue('order_number', index+1);
      listData.push(node.data);
    });
    this.listData = listData;
    if(this.syncListDataCallback) this.syncListDataCallback(listData);
    return listData;
  }

  getDefaultOrderNumberColDef(): ColDef {
    return {
      colId: 'order_number',
      headerName: 'Order',
      field: 'orderNumber',
      headerCheckboxSelection: true,
      headerCheckboxSelectionFilteredOnly: true,
      checkboxSelection: true,
      rowDrag: true,
      filter: 'agNumberColumnFilter',
      minWidth: 150
    };
  }

  override getDefaultGridParameters(): any {
    return {
      ...super.getDefaultGridParameters(),
      onRowDragEnd: (params: RowDragEndEvent) => {
        this.reIndexListDataOrderMap();
        if(this.onRowDragEndCallback) this.onRowDragEndCallback(params);
      }
    }
  }

  override addNewRow(){
    let index: number = this.gridApi.getDisplayedRowCount();
    let newRow = { id: --this.newId } as T;
    newRow.orderNumber = index+1;
    this.applyGridTransaction({ add: [newRow], addIndex: index });
    if(this.addNewRowCallback) this.addNewRowCallback(newRow, index);
  }

  override duplicateRow(id: number){
    if(!id) return;
    let node: IRowNode = this.gridApi.getRowNode(`${id}`);
    let newRow = { ...node.data } as T;
    newRow.id = --this.newId;
    newRow.orderNumber = node.data.orderNumber + 1;
    const index = node.rowIndex + 1;
    this.gridApi.forEachNode((node: IRowNode, i: number) => {
      if(i < index) return;
      node.setDataValue('order_number', node.data.orderNumber+1);
    });
    if(this.preInsertDuplicateRowCallback){
      newRow = this.preInsertDuplicateRowCallback(newRow, index);
    }
    this.applyGridTransaction({ add: [newRow], addIndex: index });
    if(this.postInsertDuplicateRowCallback) this.postInsertDuplicateRowCallback(newRow, index);
  }
}
