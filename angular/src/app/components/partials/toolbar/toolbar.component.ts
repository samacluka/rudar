import { Component, OnInit } from '@angular/core';
import { MatToolbarModule } from '@angular/material/toolbar';
import { MatButtonModule } from '@angular/material/button';
import { Router, RouterLink } from '@angular/router';
import { MatMenuModule } from '@angular/material/menu';
import { AuthService } from '../../../services/auth.service';
import { MatDialog, MatDialogRef } from '@angular/material/dialog';
import { AddNewUserDialogComponent } from '../../dialogs/add-new-user-dialog/add-new-user-dialog.component';
import { RemoveUserDialogComponent } from '../../dialogs/remove-user-dialog/remove-user-dialog.component';
import { MatDividerModule } from '@angular/material/divider';
import { ChangePasswordDialogComponent } from '../../dialogs/change-password-dialog/change-password-dialog.component';

@Component({
  selector: 'app-toolbar',
  standalone: true,
  imports: [MatToolbarModule, MatButtonModule, RouterLink, MatMenuModule, MatDividerModule],
  templateUrl: './toolbar.component.html',
  styleUrl: './toolbar.component.scss'
})
export class ToolbarComponent {

  dialogRef: MatDialogRef<any> = null;

  constructor(private authService: AuthService, private router: Router, private dialog: MatDialog){}

  isAdmin(): boolean {
    return this.authService.isAdmin();
  }

  openAddNewUserDialog(){
    this.dialogRef = this.dialog.open(AddNewUserDialogComponent);
  }

  openRemoveUserDialog(){
    this.dialogRef = this.dialog.open(RemoveUserDialogComponent);
  }

  openChangePasswordDialog(){
    this.dialogRef = this.dialog.open(ChangePasswordDialogComponent);
  }

  getUserFullName(): string {
    const user = this.authService.getCurrentUser();
    return `${user.firstName} ${user.lastName}`;
  }

  logout(): void {
    this.authService.logout();
    this.router.navigate(['/login']);
  }
}
