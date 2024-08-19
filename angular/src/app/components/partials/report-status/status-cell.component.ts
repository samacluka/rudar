import { CommonModule } from "@angular/common";
import { Component } from "@angular/core";
import { MatButtonModule } from "@angular/material/button";
import { MatIconModule } from "@angular/material/icon";
import { ICellRendererAngularComp } from "ag-grid-angular";
import { REPORT_STATUS } from "../../../models";

@Component({
    standalone: true,
    imports: [CommonModule, MatButtonModule, MatIconModule],
    template: `
        <span class="icon-wrapper">
            @if (params.data.reportStatusId === RS.UNPROCESSED) {
                <mat-icon>panorama_fish_eye</mat-icon>
            }
            @if (params.data.reportStatusId === RS.PROCESSESING) {
                <mat-icon class="processing">remove_circle</mat-icon>
            }
            @if (params.data.reportStatusId === RS.PROCESSED) {
                <mat-icon class="processed">check_circle</mat-icon>
            }
            @if (params.data.reportStatusId === RS.FAILURE) {
                <mat-icon class="failure">error</mat-icon>
            }
        </span>
    `,
    styleUrls: ['./status-cell.component.scss']
})
export class StatusCellComponent implements ICellRendererAngularComp {
    public params: any;

    public RS = {
        UNPROCESSED: REPORT_STATUS.UNPROCESSED,
        PROCESSESING: REPORT_STATUS.PROCESSING,
        PROCESSED: REPORT_STATUS.PROCESSED,
        FAILURE: REPORT_STATUS.FAILURE
    }

    agInit(params: any): void {
        this.params = params;
    }

    refresh(params: any) {
        this.params = params;
        return true;
    }    
}
   