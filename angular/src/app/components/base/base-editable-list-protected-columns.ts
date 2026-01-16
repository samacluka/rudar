import { Component } from '@angular/core';
import { MatDialog } from '@angular/material/dialog';
import { ToastrService } from 'ngx-toastr';
import { CanComponentDeactivate } from '../../guards/is-dirty.guard';
import { BreakpointObserver } from '@angular/cdk/layout';
import { BaseEditableListOrderNumberComponent } from './base-editable-list-order-number.component';
import { StaticService } from '../../services/static.service';
import { ConfirmationDialogComponent } from '../dialogs/confirmation-dialog/confirmation-dialog.component';

@Component({
    template: '',
    standalone: true
})
export abstract class BaseEditableListProtectedColumnComponent<T extends { id: number, orderNumber: number, updatable?: boolean }> extends BaseEditableListOrderNumberComponent<T> implements CanComponentDeactivate {

  nonProtectedFields: string[] = [];
  protectedDirtyRows: Map<number, number> = new Map();

  constructor(toastr: ToastrService, dialog: MatDialog, breakpointObserver: BreakpointObserver) {
    super(toastr, dialog, breakpointObserver);
  }

  override setRowAsDirty(oldRow: T, newRow: T = null): void {
    this.reconcileInstances(oldRow, newRow, this.dirtyRows);
    this.setDirtyOnProtectedColumn(oldRow, newRow);
    this.isGridDirty = this.dirtyRows.size > 0;
    this.onGridDirtyChange.emit(this.isGridDirty);
  }

  private setDirtyOnProtectedColumn(oldRow: T, newRow: T = null): void {
    if(!!oldRow?.updatable || oldRow?.id <= 0) return;

    // overwrite ignored fields
    for (let field of this.nonProtectedFields) {
      oldRow[field] = null;
      newRow[field] = null;
    }

    this.reconcileInstances(oldRow, newRow, this.protectedDirtyRows);
  }

  private reconcileInstances(oldRow: T, newRow: T, map: Map<number, number>): void {
    if(newRow === null){
      map.set(oldRow.id, StaticService.unsecureHash(oldRow));
      return;
    }

    if(oldRow.id !== newRow.id){
      console.error(`Indeterminite dirty state on ${this.itemNamePlural} list. [oldRow.id: ${oldRow.id} | newRow.id: ${newRow.id}]`);
      return;
    }

    const id: number = oldRow.id;
    const newHash: number = StaticService.unsecureHash(newRow);

    if(map.get(id) === newHash){
      map.delete(id);
    }
    else if(!map.has(id)) {
      const oldHash: number = StaticService.unsecureHash(oldRow);
      if(oldHash !== newHash){
        map.set(id, oldHash);
      }
    }
  }

  override saveDirty() {
    if(!this.httpSave) return;
    if(!this.isGridDirty) return;

    if(this.protectedDirtyRows.size > 0) {
      this.openSaveProtectedConfirmationDialog();
    } else {
      super.saveDirty();
    }
  }

  private openSaveProtectedConfirmationDialog(): void {
    let message = this.protectedDirtyRows.size > 1 ? `These ${this.itemNamePlural} have batch outputs.` : `This ${this.itemNameSingular} has batch outputs.`;
    message += ` By editing it, you may be modifying the very reason these ouputs were created. It is recommended that after editing you regenerate all outputs.`

    this.dialogRef = this.dialog.open(ConfirmationDialogComponent, {
      data: {
        title: `Save?`,
        message: message,
        confirm: {
          text: `Yes, save`,
          callback: () => {
            super.saveDirty();
            this.dialogRef.close();
          },
          that: this,
          args: []
        },
        cancel: {
          text: `No, go back`,
          callback: () => {
            this.dialogRef.close();
          },
          that: this,
          args: []
        }
      }
    });
  }
}
