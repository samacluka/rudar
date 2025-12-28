import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { MatCardModule } from '@angular/material/card'
import { MatButtonModule } from '@angular/material/button'
import { MatInputModule } from '@angular/material/input'
import {MatProgressSpinnerModule} from '@angular/material/progress-spinner';
import { FormControl, FormsModule, ReactiveFormsModule, Validators } from '@angular/forms';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatIconModule } from '@angular/material/icon';
import { MatTooltipModule } from '@angular/material/tooltip';
import { AuthService } from '../../services/auth.service';
import { ActivatedRoute, Params, Router } from '@angular/router';
import { finalize, Subscription } from 'rxjs';

@Component({
  selector: 'app-login',
  standalone: true,
  imports: [CommonModule, MatCardModule, MatButtonModule, MatInputModule, FormsModule, MatFormFieldModule, ReactiveFormsModule, MatIconModule, MatTooltipModule, MatProgressSpinnerModule],
  templateUrl: './login.component.html',
  styleUrl: './login.component.scss'
})
export class LoginComponent implements OnInit {

  passwordVisible: boolean = false;
  loggingIn: boolean = false;

  next: string;
  
  usernameFormControl = new FormControl('', [Validators.required]);
  passwordFormControl = new FormControl('', [Validators.required]);

  private loginSubscription: Subscription;
  private queryParameterSubscription: Subscription;

  constructor(private authService: AuthService, private router: Router, private route: ActivatedRoute){}

  ngOnInit(): void {
    this.queryParameterSubscription = this.route.queryParams.subscribe((params: Params) => {
      this.next = !!params?.['next'] ? params['next'] : null;
    });
  }

  loginDisabled(): boolean {
    return this.loggingIn || !!this.usernameFormControl.errors || !!this.passwordFormControl.errors;
  }

  login(): void {
    this.loggingIn = true;
    this.authService.login(this.usernameFormControl.value, this.passwordFormControl.value)
      .pipe(finalize(() => this.loggingIn = false))
      .subscribe(() => {
        this.router.navigate([this.next ?? 'reports']);
      });
  }

  ngOnDestroy(){
    if(this.loginSubscription) this.loginSubscription.unsubscribe();
    if(this.queryParameterSubscription) this.queryParameterSubscription.unsubscribe();
  }
}