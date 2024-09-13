import { inject } from '@angular/core';
import { MatDialog } from '@angular/material/dialog';
import { CanDeactivateFn } from '@angular/router';
import { Observable } from 'rxjs';
import { ConfirmationDialogComponent } from '../components/dialogs/confirmation-dialog/confirmation-dialog.component';
import { AuthService } from '../services/auth.service';

export interface CanComponentDeactivate {
  canDeactivate: () => boolean | Promise<boolean> | Observable<boolean>;
}

export const isDirtyGuard: CanDeactivateFn<CanComponentDeactivate> = (component, currentRoute, currentState, nextState) => {
  const dialog = inject(MatDialog)
  const authService = inject(AuthService);

  const isLoggedIn = authService.isLoggedIn();
  const goingToLoginPage = nextState.url === "/login";

  if(isLoggedIn && goingToLoginPage) return false;

  if(!component.canDeactivate) return true;
  
  if(component.canDeactivate()){
    return true;
  }
  else {
    const dialogRef = dialog.open(ConfirmationDialogComponent, {
      height: "55%",
      width: "35%",
      data: {
        title: `Delete?`,
        allowCloseWithoutAction: false,
        message: 'You have unsaved changes. Are you sure you want to leave?',
        confirm: {
          text: `Yes, leave`,
          callback: () => {
            dialogRef.close(true);
          },
          that: this,
          args: []
        },
        cancel: {
          text: `No, stay`,
          callback: () => {
            dialogRef.close(false);
          },
          that: this,
          args: []
        }
      }
    });
    return dialogRef.afterClosed();
  }
};
