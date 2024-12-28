import { CommonModule } from "@angular/common";
import { Component } from "@angular/core";
import { MatButtonModule } from "@angular/material/button";
import { MatIconModule } from "@angular/material/icon";
import { ICellRendererParams, IRowNode } from "ag-grid-community";
import { ICellRendererAngularComp } from "ag-grid-angular";
import { HttpService } from "../../../services/http.service";
import { ToastrService } from "ngx-toastr";
import { Subscription } from "rxjs";
import { MatTooltipModule } from "@angular/material/tooltip";
import { Task } from "../../../models";

@Component({
    standalone: true,
    imports: [CommonModule, MatButtonModule, MatIconModule, MatTooltipModule],
    template: `
        <button mat-icon-button class="verify-button" matTooltip="Mark as {{task.reviewed ? 'unreviewed' : 'reviewed'}}" color="primary" [disabled]="!task?.id" (click)="toggle()" tabindex="-1">
            @if(task.reviewed){
                <mat-icon>check_box</mat-icon>
            }
            @else {
                <mat-icon>check_box_outline_blank</mat-icon>
            }
        </button>
    `,
})
export class ReviewedCellComponent implements ICellRendererAngularComp {
    public params: ICellRendererParams | any;
    public node: IRowNode;
    public task: Task;

    agInit(params: ICellRendererParams): void {
        this.params = params;
        this.refreshNode();
    }

    refresh(params: ICellRendererParams) {
        this.params = params;
        this.refreshNode();
        return true;
    }

    private httpToggleReviewedSubscription: Subscription;

    constructor(private httpService: HttpService, private toastr: ToastrService){}

    refreshNode(): void {
        if(!this.params) return;
        this.node = this.params.api.getRowNode(this.params.data.id);
        this.task = {...this.node.data} as Task;
    }

    toggle(){
        this.task.reviewed = !this.task.reviewed;
    
        this.httpToggleReviewedSubscription = this.httpService.toggleReviewedTask(this.task.id).subscribe({
          next: (success: boolean) => {
            if(success){
              this.toastr.success(`Successfully marked task as ${this.task.reviewed ? 'reviewed' : 'unreviewed'}`, 'Success');
            }
            else {
              this.toastr.error(`Failed to mark task as ${this.task.reviewed ? 'reviewed' : 'unreviewed'} task`, 'Error');
              this.task.reviewed = !this.task.reviewed;
              this.node.setData(this.task);
            }
          },
          error: () => {
            this.toastr.error(`Failed to mark task as ${this.task.reviewed ? 'reviewed' : 'unreviewed'} task`, 'Error');
            this.task.reviewed = !this.task.reviewed;
            this.node.setData(this.task);
          }
        });
    }

    ngOnDestroy(): void {
        if(this.httpToggleReviewedSubscription) this.httpToggleReviewedSubscription.unsubscribe();
    }
}
   