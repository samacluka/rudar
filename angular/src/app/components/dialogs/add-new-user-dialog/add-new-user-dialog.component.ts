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
import { Role, User } from '../../../models';
import { ToastrService } from 'ngx-toastr';

@Component({
  selector: 'app-add-new-user-dialog',
  standalone: true,
  imports: [CommonModule, MatSelectModule, MatInputModule, ReactiveFormsModule, MatFormFieldModule, FormsModule, MatDialogModule, MatButtonModule],
  templateUrl: './add-new-user-dialog.component.html',
  styleUrl: './add-new-user-dialog.component.scss'
})
export class AddNewUserDialogComponent {

  firstName: string;
  lastName: string;
  username: string;
  password: string;
  role: Role;

  public roles: Role[];

  private httpGetRolesSubscription: Subscription;
  private httpAddNewUserSubscription: Subscription;

  constructor(private httpService: HttpService, private toastr: ToastrService, public dialogRef: MatDialogRef<AddNewUserDialogComponent>, @Inject(MAT_DIALOG_DATA) public data: any) { }

  ngOnInit(): void {
    this.httpGetRolesSubscription = this.httpService.getRoles().subscribe((roles: Role[]) => {
      this.roles = roles;
    });
  }

  addNewUser(): void {
    const newUser = {
      firstName: this.firstName,
      lastName: this.lastName,
      userName: this.username,
      passwordHash: this.password,
      role: this.role
    };

    this.httpAddNewUserSubscription = this.httpService.saveUser(newUser).subscribe((user: User) => {
      this.toastr.success(`Success created user ${user.firstName} ${user.lastName}`);
      this.dialogRef.close();
    });
  }

  hasAllRequired(): boolean {
    return !!this.firstName
            && !!this.lastName
            && !!this.username
            && !!this.password
            && !!this.role;
  }

  ngOnDestroy(): void {
    if(this.httpGetRolesSubscription) this.httpGetRolesSubscription.unsubscribe();
    if(this.httpAddNewUserSubscription) this.httpAddNewUserSubscription.unsubscribe();
  }

}
