import { CommonModule } from '@angular/common';
import { Component, EventEmitter, Output } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatDialog, MatDialogRef } from '@angular/material/dialog';
import { MatIconModule } from '@angular/material/icon';
import { GetRowIdParams, GridReadyEvent, GridOptions, GridApi, ColDef, ValueFormatterParams, CellValueChangedEvent, IRowNode, RowDragEndEvent, CellEditingStartedEvent } from 'ag-grid-community';
import { ToastrService } from 'ngx-toastr';
import { Observable, Subscription } from 'rxjs';
import { ConfirmationDialogComponent } from '../dialogs/confirmation-dialog/confirmation-dialog.component';
import { CanComponentDeactivate } from '../../guards/is-dirty.guard';
import { StaticService } from '../../services/static.service';
import { BreakpointObserver, Breakpoints, BreakpointState } from '@angular/cdk/layout';

@Component({
    template: '',
    standalone: true,
    imports: [CommonModule, MatButtonModule, MatIconModule]
})
export abstract class BaseEditableListComponent<T extends { id: number }> implements CanComponentDeactivate {

  abstract itemNameSingular: string;
  abstract itemNamePlural: string;
  abstract hasOrderNumber: boolean;
  abstract hasUpdateable: boolean;
  alwaysUpdateableFields: string[] = [];
  
  abstract listData: T[];
  private listDataOrderMap: Map<number, number>;
  selectedListData: T[] = [];
  anySelected: boolean = false;
  numSelected: number;

  isSmallScreen: boolean;
  breakpointState: BreakpointState;
  gridListCols: number;

  gridApi: GridApi;
  isGridDirty: boolean = false;
  dirtyRows: Map<number, number> = new Map();
  @Output() onGridDirtyChange: EventEmitter<boolean> = new EventEmitter<boolean>();

  abstract getGridOptions(): GridOptions;

  httpGet?(): Observable<T[]>;
  httpSave?(list: T[]): Observable<T[]>;
  httpDelete?(list: T[]): Observable<void>;

  syncListDataCallback?(allListData?: T[]): void;
  applyGridTransactionCallback?(transaction: any, result: any): void;
  addNewRowCallback?(newRow: T, index: number): void;
  preInsertDuplicateRowCallback?(newRow: T, index: number): T;
  postInsertDuplicateRowCallback?(newRow: T, index: number): void;
  onRowDragEndCallback?(params: RowDragEndEvent): void;
  onCellValueChangedCallback?(event: CellValueChangedEvent): void;
  httpGetCallback?(retrievedListData?: T[]): void;
  httpSaveCallback?(oldRowsToSave: T[], newSavedRows: T[]): void;
  httpDeleteCallback?(deleted: T[]): void;

  dialogRef: MatDialogRef<any> = null;

  httpGetSubscription: Subscription;
  httpSaveSubscription: Subscription;
  httpDeleteSubscription: Subscription;
  private breakpointObserverSubscription: Subscription;

  constructor(protected toastr: ToastrService, protected dialog: MatDialog, protected breakpointObserver: BreakpointObserver) {
    this.breakpointObserverSubscription = this.breakpointObserver.observe([Breakpoints.XSmall, Breakpoints.Small, Breakpoints.Handset]).subscribe((result: BreakpointState) => {
      this.breakpointState = result;
      this.isSmallScreen = result.matches;
      this.gridListCols = result.matches ? 1 : 2;
    });
  }

  getListData(){
    if(!this.httpGet) return;
    this.httpGetSubscription = this.httpGet().subscribe((newListData: T[]) => {
      this.listData = newListData;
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
    
    if(this.hasOrderNumber){
      let listData: T[] = [];
      this.gridApi.forEachNode((node: IRowNode, index: number) => {
        if(this.listDataOrderMap.get(node.data.id) !== node.rowIndex) {
          this.setRowAsDirty({...node.data} as T, {...node.data, orderNumber: index+1} as T);
          node.setData(Object.assign({}, node.data, {orderNumber: index+1}));
          this.listDataOrderMap.set(node.data.id, index);
        }
        listData.push(node.data);
      });
      this.listData = listData;
      if(this.syncListDataCallback) this.syncListDataCallback(listData);
      return listData;
    }
    
    return this.listData;
  }

  syncListData(): T[] {
    let listData: T[] = [];
    this.gridApi.forEachNode((node: IRowNode, index: number) => {
      if(this.hasOrderNumber) {
        node.setData(Object.assign({}, node.data, {orderNumber: index+1}));
      }
      listData.push(node.data);
    });
    this.listData = listData;
    if(this.syncListDataCallback) this.syncListDataCallback(listData);
    return listData;
  }

  getDefaultIDColDef(): ColDef {
    return {
        headerName: 'ID',
        field: 'id',
        headerCheckboxSelection: true,
        headerCheckboxSelectionFilteredOnly: true,
        checkboxSelection: true,
        rowDrag: true,
        filter: 'agNumberColumnFilter',
        valueFormatter: (params: ValueFormatterParams) => params.data.id > 0 ? params.data.id : '',
        minWidth: 150
    };
  }

  getDefaultOrderNumberColDef(): ColDef {
    return {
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

  getDefaultGridParameters(): any {
    return {
        defaultColDef: { flex: 1, minWidth: 200, suppressMovable: this.isSmallScreen },
        getRowId: (params: GetRowIdParams): string => `${params.data.id}`,
        onGridReady: (params: GridReadyEvent) => { this.gridApi = params.api },
        onSelectionChanged: (_) => {
          this.selectedListData = this.gridApi.getSelectedRows();
          this.anySelected = this.selectedListData?.length !== 0;
          this.numSelected = this.selectedListData?.length ?? 0;
        },
        rowDragManaged: true,
        rowDragMultiRow: true,
        rowSelection: "multiple",
        suppressRowClickSelection: true,
        undoRedoCellEditing: true,
        undoRedoCellEditingLimit: 10,
        singleClickEdit: true,
        tooltipShowDelay: 0,
        tooltipHideDelay: 3000,
        tooltipMouseTrack: true,
        onRowDragEnd: (params: RowDragEndEvent) => {
          this.reIndexListDataOrderMap();
          if(this.onRowDragEndCallback) this.onRowDragEndCallback(params);
        },
        onCellEditingStarted: (event: CellEditingStartedEvent) => {
          const isFirstClick: boolean = event.event === null; // onClick = null | onKeydown = Event // this prevents popups while tabbing

          if(this.hasUpdateable && isFirstClick && !event.data.updatable && event.data.id > 0 && !this.dirtyRows.has(event.data.id) && !this.alwaysUpdateableFields.includes(event.column.getColId())) {
            this.dialogRef = this.dialog.open(ConfirmationDialogComponent, {
              data: {
                title: `Edit?`,
                message: `This ${this.itemNameSingular} has batch outputs. By editing it, you may be modifying the very reason these ouputs were created. It is recommended that after editing you regenerate all outputs. Do you wish to continue editing?`,
                confirm: {
                  text: `Yes, edit`,
                  callback: () => {
                    this.dialogRef.close();
                  },
                  that: this,
                  args: []
                },
                cancel: {
                  text: `No, go back`,
                  callback: () => {
                    this.gridApi.stopEditing(true);
                    this.dialogRef.close();
                  },
                  that: this,
                  args: []
                }
              }
            });
          }
        },
        onCellValueChanged: (event: CellValueChangedEvent) => {
            if(event.newValue === event.oldValue){
              return;
            }
            else if(event.data.id) {
              const oldRow: T = StaticService.setNestedProperty({...event.data} as T, event.colDef.field, event.oldValue);
              const newRow: T = StaticService.setNestedProperty({...event.data} as T, event.colDef.field, event.newValue);
              this.setRowAsDirty(oldRow, newRow);
            }
            if(this.onCellValueChangedCallback) this.onCellValueChangedCallback(event);
        }
    };
  }

  applyGridTransaction(transaction: any) {
    const result = this.gridApi?.applyTransaction(transaction) ?? null;
    if(result == null) return;
    
    result.add.forEach((row: any) => this.dirtyRows.delete(row.data.id));
    result.update.forEach((row: any) => this.dirtyRows.delete(row.data.id));
    result.remove.forEach((row: any) => this.dirtyRows.delete(row.data.id));
    
    this.isGridDirty = this.dirtyRows.size > 0;
    this.onGridDirtyChange.emit(this.isGridDirty);

    if(this.applyGridTransactionCallback) this.applyGridTransactionCallback(transaction, result);
  }

  setRowAsDirty(oldRow: T, newRow: T = null): void {
    if(newRow === null){
      this.dirtyRows.set(oldRow.id, StaticService.unsecureHash(oldRow));
      this.isGridDirty = true;
      this.onGridDirtyChange.emit(this.isGridDirty);
      return;
    }

    if(oldRow.id !== newRow.id){
      console.error(`Indeterminite dirty state on ${this.itemNamePlural} list. [oldRow.id: ${oldRow.id} | newRow.id: ${newRow.id}]`);
      return;
    }

    const id: number = oldRow.id;
    const newHash: number = StaticService.unsecureHash(newRow);

    if(this.dirtyRows.get(id) === newHash){
      this.dirtyRows.delete(id);
      this.isGridDirty = this.dirtyRows.size > 0;
      this.onGridDirtyChange.emit(this.isGridDirty);
    }
    else if(!this.dirtyRows.has(id)) {
      const oldHash: number = StaticService.unsecureHash(oldRow);
      this.dirtyRows.set(id, oldHash);
      this.isGridDirty = true;
      this.onGridDirtyChange.emit(this.isGridDirty);
    }
  }

  newId: number = 0;
  addNewRow(){
    let index: number = this.gridApi.getDisplayedRowCount();
    let newRow = { id: --this.newId } as T;
    if(this.hasOrderNumber) newRow['orderNumber'] = index+1;
    this.applyGridTransaction({ add: [newRow], addIndex: index });
    if(this.addNewRowCallback) this.addNewRowCallback(newRow, index);
  }

  duplicateRow(id: number){
    if(!id) return;
    let node: IRowNode = this.gridApi.getRowNode(`${id}`);
    let newRow = { ...node.data } as T;
    newRow.id = --this.newId;
    const index = node.rowIndex + 1;
    if(this.preInsertDuplicateRowCallback){
      newRow = this.preInsertDuplicateRowCallback(newRow, index);
    }
    this.applyGridTransaction({ add: [newRow], addIndex: index });
    this.reIndexListDataOrderMap();
    if(this.postInsertDuplicateRowCallback) this.postInsertDuplicateRowCallback(newRow, index);
  }

  saveDirty() {
    if(!this.httpSave) return;
    if(!this.isGridDirty) return;

    let toBeSaved: T[] = [];
    this.gridApi.forEachNode((node, i) => {
        let item = {...node.data} as T
        if(this.dirtyRows.has(node.data.id)){
            toBeSaved.push(item);
        }
    });

    if(toBeSaved.length == 0) return;

    const toRemove: T[] = toBeSaved.filter(t => t.id < 0);
    const toUpdateIds: number[] = toBeSaved.filter(t => t.id > 0).map(t => t.id);

    this.httpSaveSubscription = this.httpSave(toBeSaved).subscribe((saved: T[]) => {
      if(saved.length){
        let toAdd: T[] = [];
        let toUpdate: T[] = [];

        for(const s of saved){
            if(toUpdateIds.includes(s.id)){
                toUpdate.push(s);
            }
            else {
                toAdd.push(s);
            }
        }

        this.toastr.success(`Successfully saved ${toBeSaved.length > 1 ? this.itemNamePlural : this.itemNameSingular}`, 'Success');
        this.applyGridTransaction({add: toAdd, update: toUpdate, remove: toRemove});
      }
      else {
        this.toastr.error(`There was a problem while saving the ${toBeSaved.length > 1 ? this.itemNamePlural : this.itemNameSingular}`, 'Error');
      }

      if(this.httpSaveCallback) this.httpSaveCallback(toBeSaved, saved);
    });
  }

  openDeleteConfirmationDialog(manualDelete: T[] = null){
    if(!this.httpDelete) return;
    const manualMode = manualDelete && manualDelete.length;
    if(!this.anySelected && !manualMode) return;

    let toDelete: T[];
    if(manualMode){
      toDelete = [...manualDelete];
    }
    else {
      toDelete = this.gridApi.getSelectedNodes().map((node: IRowNode) => node.data as T);
    }
     
    const message = `Are you sure you would like to delete ${toDelete.length} ${toDelete.length > 1 ? this.itemNamePlural : this.itemNameSingular}?`;

    this.dialogRef = this.dialog.open(ConfirmationDialogComponent, {
      data: {
        title: `Delete?`,
        message: message,
        confirm: {
          text: `Confirm`,
          callback: () => {
            this.deleteRows(toDelete);
            if(!manualMode) this.gridApi.deselectAll();
            this.dialogRef.close();
          },
          that: this,
          args: []
        },
        cancel: {
          text: `Cancel`,
          callback: () => {
            this.dialogRef.close();
          },
          that: this,
          args: []
        }
      }
    });
  }

  deleteRows(toDelete: T[]){
    if(!this.httpDelete) return;

    let toDeleteFromDB = toDelete.filter(td => td.id > 0);

    if(toDeleteFromDB.length === 0){
      this.afterDeletion(toDelete);
      return;
    }

    this.httpDeleteSubscription = this.httpDelete(toDeleteFromDB).subscribe(() => {
      this.afterDeletion(toDelete);
    });
  }

  private afterDeletion(deleted: T[]){
    this.toastr.success(`${deleted.length} ${deleted.length > 0 ? this.itemNamePlural : this.itemNameSingular} deleted`, 'Success');
    this.applyGridTransaction({remove: deleted});
    this.syncListData();
    if(this.httpDeleteCallback) this.httpDeleteCallback(deleted);
  }

  ngOnDestroy(): void {
    if(this.breakpointObserverSubscription) this.breakpointObserverSubscription.unsubscribe();
    if(this.httpGetSubscription) this.httpGetSubscription.unsubscribe();
    if(this.httpSaveSubscription) this.httpSaveSubscription.unsubscribe();
    if(this.httpDeleteSubscription) this.httpDeleteSubscription.unsubscribe();
  }

  canDeactivate(): boolean {
    return !this.isGridDirty;
  }
}
