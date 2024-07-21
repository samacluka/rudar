import { CommonModule } from "@angular/common";
import { Component } from "@angular/core";
import { MatButtonModule } from "@angular/material/button";
import { MatIconModule } from "@angular/material/icon";
import { ICellRendererAngularComp } from "ag-grid-angular";

@Component({
    standalone: true,
    imports: [CommonModule, MatButtonModule, MatIconModule],
    template: `
        <button mat-icon-button color="primary" aria-label="Add Sibling" title="Add Sibling" (click)="params.that.addSiblingBudgetLine(params)">
            <mat-icon>plus_one</mat-icon>
        </button>
        <button mat-icon-button color="primary" aria-label="Add Child" title="Add Child" (click)="params.that.addChildBudgetLine(params)">
            <mat-icon>child_care</mat-icon>
        </button>
        <button mat-icon-button color="warn" aria-label="Delete" title="Delete" (click)="params.that.deleteBudgetLine(params)">
            <mat-icon>delete</mat-icon>
        </button>
    `,
})
export class ActionsCellComponent implements ICellRendererAngularComp {
    public params: any;

    agInit(params: any): void {
        this.params = params;
    }

    refresh(params: any) {
        this.params = params;
        return true;
    }    
}
   