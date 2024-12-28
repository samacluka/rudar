import { CommonModule } from '@angular/common';
import { Component, Input } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { MatButtonModule } from '@angular/material/button';
import { MatFormFieldModule } from '@angular/material/form-field';
import {MatDatepickerModule} from '@angular/material/datepicker';
import { MatIconModule } from '@angular/material/icon';
import { MatInputModule } from '@angular/material/input';
import { Answer, Prompt, Report } from '../../../../models';
import { MatSelectModule } from '@angular/material/select';
import { Subscription } from 'rxjs';
import { HttpService } from '../../../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { MatTooltipModule } from '@angular/material/tooltip';

@Component({
  selector: 'app-answer-edit',
  standalone: true,
  imports: [CommonModule, MatButtonModule, MatIconModule, FormsModule, MatFormFieldModule, MatInputModule, MatDatepickerModule, MatSelectModule, MatTooltipModule],
  templateUrl: './answer-edit.component.html',
  styleUrl: './answer-edit.component.scss'
})
export class AnswerEditComponent {

  editting: boolean = false;

  @Input() report: Report;
  @Input() prompt: Prompt;

  private _answer: Answer;
  @Input()
  get answer(): Answer {
    return this._answer;
  }
  set answer(answer: Answer) {
    if(answer){
      this._answer = answer;
    } else {
      this._answer = {
        id: null,
        reportId: this.report?.id,
        promptId: this.prompt?.id,
        answer: null,
        verified: false
      } as Answer;
    }
  }

  private httpVerifyAnswerSubscription: Subscription;
  private httpSaveAnswerSubscription: Subscription;

  constructor(private httpService: HttpService, private toastr: ToastrService){}

  toggleVerified(){
    this.answer.verified = !this.answer.verified;
    this.httpVerifyAnswerSubscription = this.httpService.verifyAnswer(this.answer.id).subscribe({
      next: (success: boolean) => {
        if(success){
          this.toastr.success(`Successfully ${this.answer.verified ? 'verified' : 'unverified'} answer`, 'Success');
        }
        else {
          this.toastr.error(`Failed to ${this.answer.verified ? 'verify' : 'unverify'} answer`, 'Error');
          this.answer.verified = !this.answer.verified;
        }
      },
      error: () => {
        this.toastr.error(`Failed to ${this.answer.verified ? 'verify' : 'unverify'} answer`, 'Error');
        this.answer.verified = !this.answer.verified;
      }
    });
  }

  save(){
    this.httpSaveAnswerSubscription = this.httpService.saveAnswer(this.answer).subscribe((answer: Answer) => {
      if(answer){
        this.answer = answer;
        this.editting = false;
        this.toastr.success(`Successfully saved answer`, 'Success');
      }
      else {
        this.toastr.error(`Failed to save answer`, 'Error');
      }
    });
  }

  ngOnDestroy(): void {
    if(this.httpVerifyAnswerSubscription) this.httpVerifyAnswerSubscription.unsubscribe();
    if(this.httpSaveAnswerSubscription) this.httpSaveAnswerSubscription.unsubscribe();
  }

}
