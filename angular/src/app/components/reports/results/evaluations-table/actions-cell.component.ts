import { CommonModule } from "@angular/common";
import { Component } from "@angular/core";
import { MatButtonModule } from "@angular/material/button";
import { MatIconModule } from "@angular/material/icon";
import { ICellRendererParams } from "ag-grid-community";
import { ICellRendererAngularComp } from "ag-grid-angular";
import { HttpService } from "../../../../services/http.service";
import { ToastrService } from "ngx-toastr";
import { Subscription } from "rxjs";
import { MatTooltipModule } from "@angular/material/tooltip";
import { Evaluation } from "../../../../models";

@Component({
    standalone: true,
    imports: [CommonModule, MatButtonModule, MatIconModule, MatTooltipModule],
    template: `
        <button mat-icon-button class="verify-button" [matTooltip]="params.that.report.evaluations[params.data.id]?.verified ? 'Unverify' : 'Verify'" color="primary" [disabled]="!params.that.report.evaluations[params.data.id]?.id" (click)="toggle(params.data.id)" tabindex="-1">
            @if(params.that.report.evaluations[params.data.id]?.verified){
                <mat-icon>verified</mat-icon>
            }
            @else {
                <mat-icon>remove_circle_outline</mat-icon>
            }
        </button>
        <button mat-icon-button color="primary" aria-label="Download" matTooltip="Save" (click)="save(params.that.report.evaluations[params.data.id])">
            <mat-icon>save</mat-icon>
        </button>
    `,
})
export class ActionsCellComponent implements ICellRendererAngularComp {
    public params: ICellRendererParams | any;

    agInit(params: ICellRendererParams): void {
        this.params = params;
    }

    refresh(params: ICellRendererParams) {
        this.params = params;
        return true;
    }

    private httpSaveEvaluationSubscription: Subscription;
    private httpVerifyEvaluationSubscription: Subscription;

    constructor(private httpService: HttpService, private toastr: ToastrService){}

    toggle(expressionId: number): void {
        if(this.params.that.report.evaluations[expressionId] === null && this.params.that.report.evaluations[expressionId] === undefined) return;
        
        const evaluation: Evaluation = this.params.that.report.evaluations[expressionId];
        const newVal: boolean = !this.params.that.report.evaluations[expressionId]?.verified;
        this.params.that.report.evaluations[expressionId].verified = newVal;

        this.httpVerifyEvaluationSubscription = this.httpService.verifyEvaluation(evaluation.id).subscribe((success: boolean) => {
            if(success){
                this.toastr.success(`Successfully ${newVal ? 'verified' : 'unverified'} expression`, 'Success');
            }
            else {
                this.params.that.report.evaluations[expressionId].verified = !newVal;
                this.toastr.error(`Failed to ${newVal ? 'verified' : 'unverified'} expression`, 'Error');
            }
        });
    }

    save(evaluationToSave: Evaluation): void {
        this.httpSaveEvaluationSubscription = this.httpService.saveEvaluation(evaluationToSave).subscribe((savedEvaluation: Evaluation) => {
            if(evaluationToSave.value === savedEvaluation.value){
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
   