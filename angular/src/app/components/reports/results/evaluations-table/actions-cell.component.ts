
import { Component } from "@angular/core";
import { MatButtonModule } from "@angular/material/button";
import { MatIconModule } from "@angular/material/icon";
import { ICellRendererParams } from "ag-grid-community";
import { ICellRendererAngularComp } from "ag-grid-angular";
import { HttpService } from "../../../../services/http.service";
import { ToastrService } from "ngx-toastr";
import { Subscription } from "rxjs";
import { MatTooltipModule } from "@angular/material/tooltip";
import { Evaluation, Expression } from "../../../../models";
import { ModelUtil } from '../../../../utils/model-util';

@Component({
    imports: [MatButtonModule, MatIconModule, MatTooltipModule],
    template: `
        <button matIconButton class="verify-button" [matTooltip]="evaluation?.verified ? 'Unverify' : 'Verify'" color="primary" [disabled]="!evaluation?.id" (click)="toggle()" tabindex="-1">
            @if(evaluation?.verified){
                <mat-icon>verified</mat-icon>
            }
            @else {
                <mat-icon>remove_circle_outline</mat-icon>
            }
        </button>
        <button matIconButton color="primary" aria-label="Download" matTooltip="Save" (click)="save()">
            <mat-icon>save</mat-icon>
        </button>
    `
})
export class ActionsCellComponent implements ICellRendererAngularComp {
    public params: ICellRendererParams | any;

    public expression: Expression;
    public evaluation: Evaluation;

    agInit(params: ICellRendererParams): void {
        this.params = params;
        this.expression = {...params.data.id} as Expression;
        this.evaluation = this.params.that.evaluations.get(params.data.id) as Evaluation;
    }

    refresh(params: ICellRendererParams) {
        this.params = params;
        this.expression = {...params.data.id} as Expression;
        this.evaluation = this.params.that.evaluations.get(params.data.id) as Evaluation;
        return true;
    }

    private httpSaveEvaluationSubscription: Subscription;
    private httpVerifyEvaluationSubscription: Subscription;

    constructor(private httpService: HttpService, private toastr: ToastrService){}

    toggle(): void {
        if(this.evaluation === null && this.evaluation === undefined) return;
        
        this.evaluation.verified = this.evaluation?.verified;

        this.httpVerifyEvaluationSubscription = this.httpService.verifyEvaluation(this.evaluation.id).subscribe({
            next: (success: boolean) => {
                if(success){
                    this.toastr.success(`Successfully ${this.evaluation?.verified ? 'verified' : 'unverified'} expression`, 'Success');
                }
                else {
                    this.toastr.error(`Failed to ${this.evaluation?.verified ? 'verify' : 'unverify'} expression`, 'Error');
                    this.evaluation.verified = !this.evaluation?.verified;
                }
            },
            error: () => {
                this.toastr.error(`Failed to ${this.evaluation?.verified ? 'verify' : 'unverify'} expression`, 'Error');
                this.evaluation.verified = !this.evaluation?.verified;
            }
        });
    }

    save(): void {
        this.httpSaveEvaluationSubscription = this.httpService.saveEvaluation(this.evaluation).subscribe((savedEvaluation: Evaluation) => {
            const thisValue = ModelUtil.getValueFromDataType(this.evaluation);
            const savedValue = ModelUtil.getValueFromDataType(savedEvaluation);
            if(thisValue === savedValue){
                this.toastr.success(`Successfully saved evaluated expression`, 'Success');
            }
            else {
                this.toastr.error(`Failed to save evaluated expression`, 'Error');
            }
        });
    }

    ngOnDestroy(): void {
        if(this.httpVerifyEvaluationSubscription) this.httpVerifyEvaluationSubscription.unsubscribe();
        if(this.httpSaveEvaluationSubscription) this.httpSaveEvaluationSubscription.unsubscribe();
    }
}
   