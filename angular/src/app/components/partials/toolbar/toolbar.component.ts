import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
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
import { MatIconModule } from '@angular/material/icon';
import { MatSidenavModule } from '@angular/material/sidenav';
import { BreakpointObserver, Breakpoints } from '@angular/cdk/layout';
import { Subscription } from 'rxjs';
import { HttpService } from '../../../services/http.service';
import { SystemSettings } from '../../../models';

@Component({
    selector: 'app-toolbar',
    imports: [CommonModule, MatToolbarModule, MatButtonModule, RouterLink, MatMenuModule, MatDividerModule, MatIconModule, MatSidenavModule],
    templateUrl: './toolbar.component.html',
    styleUrl: './toolbar.component.scss'
})
export class ToolbarComponent implements OnInit {

  isSmallScreen: boolean = false;
  isSidenavOpen: boolean = false;

  systemSettings: SystemSettings;

  breakpointSubscription: Subscription;
  systemSettingsSubscription: Subscription;

  dialogRef: MatDialogRef<any> = null;

  constructor(private authService: AuthService, private httpService: HttpService, private router: Router, private dialog: MatDialog, private breakpointObserver: BreakpointObserver){}

  ngOnInit(): void {
    this.systemSettingsSubscription = this.httpService.getSystemSettings().subscribe((systemSettings: SystemSettings) => {
      this.systemSettings = systemSettings;
    });

    this.breakpointSubscription = this.breakpointObserver.observe([Breakpoints.Small, Breakpoints.Handset])
      .subscribe(result => {
        this.isSmallScreen = result.matches;
        if (!this.isSmallScreen) {
          this.isSidenavOpen = false;
        }
      });
  }

  toggleSidenav(): void {
    this.isSidenavOpen = !this.isSidenavOpen;
  }

  openRabbit(): void {
    const protocol: string = window.location.protocol;
    const host: string = window.location.hostname.replace(this.systemSettings.missionControlSubDomain, this.systemSettings.rabbitMQSubDomain);
    const port: string = !!this.systemSettings.rabbitMQPort && this.systemSettings.rabbitMQPort !== "80" && this.systemSettings.rabbitMQPort !== "443" ? `:${this.systemSettings.rabbitMQPort}` : '';
    window.open(`${protocol}//${host}${port}`, '_blank');
  }

  openSuperSet(): void {
    const protocol: string = window.location.protocol;
    const host: string = window.location.hostname.replace(this.systemSettings.missionControlSubDomain, this.systemSettings.superSetSubDomain);
    const port: string = !!this.systemSettings.superSetPort && this.systemSettings.superSetPort !== "80" && this.systemSettings.superSetPort !== "443" ? `:${this.systemSettings.superSetPort}` : '';
    window.open(`${protocol}//${host}${port}`, '_blank');
  }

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
    if(!user) return "";
    return `${user.firstName} ${user.lastName}`;
  }

  logout(): void {
    this.authService.logout();
    this.router.navigate(['login'], {queryParams: { next: window.location.pathname }});
  }

  ngOnDestroy(): void {
    if(this.breakpointSubscription) this.breakpointSubscription.unsubscribe();
  }
}
