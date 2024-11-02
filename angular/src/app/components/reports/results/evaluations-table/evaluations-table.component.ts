import { Component, Input } from '@angular/core';
import { MatIconModule } from '@angular/material/icon';
import { Evaluation, Expression, Report } from '../../../../models';
import { MatTooltipModule } from '@angular/material/tooltip';
import { Subscription } from 'rxjs';
import { ToastrService } from 'ngx-toastr';
import { HttpService } from '../../../../services/http.service';
import { MatButtonModule } from '@angular/material/button';

@Component({
  selector: 'app-evaluations-table',
  standalone: true,
  imports: [MatButtonModule, MatIconModule, MatTooltipModule],
  templateUrl: './evaluations-table.component.html',
  styleUrl: './evaluations-table.component.scss'
})
export class EvaluationsTableComponent {

  @Input() report: Report;
  @Input() variables: Map<string, number>;
  @Input() expressions: Expression[];

  httpVerifyAnswerSubscription: Subscription;

  constructor(private httpService: HttpService, private toastr: ToastrService){}

  populate(expression: Expression): string {
    let exp: string = expression.expression;
    const foundVariables = this.getVariables(exp);

    for (const variable of foundVariables) {
      const value = this.variables.get(variable);
      if (value !== undefined) {
        exp = exp.replace(new RegExp(`\\$${variable}`, 'g'), value.toString());
      }
    }

    return exp;
  }

  getVariables(expression: string): string[] {
      const pattern = /\$([a-zA-Z0-9_]+)/g;
      const matches = expression.match(pattern);
      return matches ? matches.map(match => match.slice(1)) : [];
  }

  toggleVerifiedEvaluation(expressionId: number): void {
    if(this.report.evaluations[expressionId] === null && this.report.evaluations[expressionId] === undefined) return;
    
    const evaluation: Evaluation = this.report.evaluations[expressionId];
    const newVal: boolean = !this.report.evaluations[expressionId]?.verified;
    this.report.evaluations[expressionId].verified = newVal;

    this.httpVerifyAnswerSubscription = this.httpService.verifyEvaluation(evaluation.id).subscribe((success: boolean) => {
      if(success){
        this.toastr.success(`Successfully ${newVal ? 'verified' : 'unverified'} answer`, 'Success');
      }
      else {
        this.report.evaluations[expressionId].verified = !newVal;
        this.toastr.error(`Failed to ${newVal ? 'verified' : 'unverified'} answer`, 'Error');
      }
    });
  }

  ngOnDestroy(): void {
    if(this.httpVerifyAnswerSubscription) this.httpVerifyAnswerSubscription.unsubscribe();
  }

}
