import { CommonModule } from '@angular/common';
import { Component, Inject } from '@angular/core';
import { FormsModule, ReactiveFormsModule } from '@angular/forms';
import { MatButtonModule } from '@angular/material/button';
import { MAT_DIALOG_DATA, MatDialogModule, MatDialogRef } from '@angular/material/dialog';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatInputModule } from '@angular/material/input';
import { MatSelectModule } from '@angular/material/select';
import { Subscription } from 'rxjs';
import { HttpService } from '../../../services/http.service';
import { Role, User, UserDTO } from '../../../models';
import { ToastrService } from 'ngx-toastr';
import { AuthService } from '../../../services/auth.service';

@Component({
  selector: 'app-change-password-dialog',
  standalone: true,
  imports: [CommonModule, MatSelectModule, MatInputModule, ReactiveFormsModule, MatFormFieldModule, FormsModule, MatDialogModule, MatButtonModule],
  templateUrl: './change-password-dialog.component.html',
  styleUrl: './change-password-dialog.component.scss'
})
export class ChangePasswordDialogComponent {

  password: string;
  confirmation: string;

  private httpChangePasswordSubscription: Subscription;

  constructor(private httpService: HttpService, private toastr: ToastrService, private authService: AuthService, public dialogRef: MatDialogRef<ChangePasswordDialogComponent>, @Inject(MAT_DIALOG_DATA) public data: any) { }

  ngOnInit(): void {
  }

  commitChange(): void {
    let currentUser: UserDTO = { passwordHash: this.password, ...this.authService.getCurrentUser() };

    this.httpChangePasswordSubscription = this.httpService.changePassword(currentUser).subscribe((user: User) => {
      this.toastr.success(`Success changed your password`);
      this.dialogRef.close();
    });
  }

  hasAllRequired(): boolean {
    return !!this.password && !!this.confirmation && this.password === this.confirmation;
  }

  ngOnDestroy(): void {
    if(this.httpChangePasswordSubscription) this.httpChangePasswordSubscription.unsubscribe();
  }

}
