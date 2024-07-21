import { CommonModule } from "@angular/common";
import { Component } from "@angular/core";
import { MatButtonModule } from "@angular/material/button";
import { MatIconModule } from "@angular/material/icon";
import { ICellRendererAngularComp } from "ag-grid-angular";

@Component({
    standalone: true,
    imports: [CommonModule, MatButtonModule, MatIconModule],
    template: `
        <button mat-icon-button color="primary" aria-label="Download" title="Download" (click)="params.that.downloadPDF(params)">
            <mat-icon>cloud_download</mat-icon>
        </button>
        <button mat-icon-button color="warn" aria-label="Delete" title="Delete" (click)="params.that.openDeleteReportsConfirmationDialog(params)">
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
   