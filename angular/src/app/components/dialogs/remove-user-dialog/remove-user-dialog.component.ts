import { Component, Inject, OnInit } from '@angular/core';
import { MAT_DIALOG_DATA, MatDialogModule, MatDialogRef } from '@angular/material/dialog';
import { AddNewUserDialogComponent } from '../add-new-user-dialog/add-new-user-dialog.component';
import { Observable, of, startWith, Subscription, switchMap } from 'rxjs';
import { HttpService } from '../../../services/http.service';
import { User } from '../../../models';
import { MatAutocompleteModule, MatAutocompleteSelectedEvent } from '@angular/material/autocomplete';
import { MatFormFieldModule } from '@angular/material/form-field';
import { FormControl, ReactiveFormsModule } from '@angular/forms';
import { MatInputModule } from '@angular/material/input';
import { CommonModule } from '@angular/common';
import { ToastrService } from 'ngx-toastr';
import { MatButtonModule } from '@angular/material/button';

@Component({
  selector: 'app-remove-user-dialog',
  standalone: true,
  imports: [CommonModule, MatAutocompleteModule, MatInputModule, ReactiveFormsModule, MatFormFieldModule, MatDialogModule, MatButtonModule],
  templateUrl: './remove-user-dialog.component.html',
  styleUrl: './remove-user-dialog.component.scss'
})
export class RemoveUserDialogComponent implements OnInit {

  public filteredUsers: Observable<User[]>;
  public selectedUser: User;
  private allUsers: User[] = [];

  formControl = new FormControl('');

  private httpGetAllUsersSubscription: Subscription;
  private httpDeleteUsersSubscription: Subscription;

  constructor(private httpService: HttpService, private toastr: ToastrService, public dialogRef: MatDialogRef<AddNewUserDialogComponent>, @Inject(MAT_DIALOG_DATA) public data: any) {
    this.filteredUsers = this.formControl.valueChanges.pipe(
      startWith(null),
      switchMap(searchKey => {
          if (!this.allUsers.length) {
              return of([]);
          }
          const opts = searchKey ? this._filter(searchKey) : this.allUsers.slice();
          return of(opts)
          })
      );
  }

  ngOnInit(): void {
    this.httpGetAllUsersSubscription = this.httpService.getAllUsers().subscribe((users: User[]) => {
      this.allUsers = users;
      this.formControl.setValue('');
      console.log(this.allUsers);
      console.log(this.filteredUsers);
    });
  }

  getFullName(user: User): string {
    return `${user.firstName} ${user.lastName}`;
  }

  onSelect(event: MatAutocompleteSelectedEvent): void {
    const selectedUser = event.option.value;
    if (this.selectedUser !== selectedUser) {
        this.selectedUser = selectedUser;
        this.formControl.setValue(this.getFullName(selectedUser));
    }
  }

  deleteSelectedUser(){
    this.httpDeleteUsersSubscription = this.httpService.deleteUser(this.selectedUser).subscribe(() => {
      this.toastr.success(`Successfully deleted user ${this.getFullName(this.selectedUser)}`);
      this.dialogRef.close();
    });
  }

  private _filter(searchKey: any): any[] {
    if(!searchKey) return this.allUsers;
    if(searchKey instanceof String) searchKey = searchKey.toLowerCase();
    else searchKey = this.getFullName(searchKey).toLowerCase();
    return this.allUsers.filter(option => this.getFullName(option)?.toLowerCase().includes(searchKey));
  }

  ngOnDestroy(): void {
    if(this.httpGetAllUsersSubscription) this.httpGetAllUsersSubscription.unsubscribe();
    if(this.httpDeleteUsersSubscription) this.httpDeleteUsersSubscription.unsubscribe();
  }

}
