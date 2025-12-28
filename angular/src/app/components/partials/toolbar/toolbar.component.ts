import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { MatToolbarModule } from '@angular/material/toolbar';
import { MatButtonModule } from '@angular/material/button';
import { ActivatedRoute, Router, RouterLink } from '@angular/router';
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

@Component({
  selector: 'app-toolbar',
  standalone: true,
  imports: [CommonModule, MatToolbarModule, MatButtonModule, RouterLink, MatMenuModule, MatDividerModule, MatIconModule, MatSidenavModule],
  templateUrl: './toolbar.component.html',
  styleUrl: './toolbar.component.scss'
})
export class ToolbarComponent implements OnInit {

  isSmallScreen: boolean = false;
  isSidenavOpen: boolean = false;

  breakpointSubscription: Subscription;

  dialogRef: MatDialogRef<any> = null;

  constructor(private authService: AuthService, private router: Router, private route: ActivatedRoute, private dialog: MatDialog, private breakpointObserver: BreakpointObserver){}

  ngOnInit(): void {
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
    const rabbitHost: string = window.location.hostname.replace('mc.', 'rabbit.');
    const rabbitPort: string = window.location.port ? `:15672` : '';
    window.open(`${protocol}//${rabbitHost}${rabbitPort}`, '_blank');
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
    this.router.navigate(['login'], {queryParams: { next: this.route.routeConfig.path }});
  }

  ngOnDestroy(): void {
    if(this.breakpointSubscription) this.breakpointSubscription.unsubscribe();
  }
}
