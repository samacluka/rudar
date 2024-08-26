import { CommonModule } from "@angular/common";
import { Component } from "@angular/core";
import { MatButtonModule } from "@angular/material/button";
import { MatIconModule } from "@angular/material/icon";
import { ICellRendererAngularComp } from "ag-grid-angular";
import { HttpService } from "../../../../services/http.service";
import { ToastrService } from "ngx-toastr";
import { Subscription } from "rxjs";
import { MatTooltipModule } from "@angular/material/tooltip";

@Component({
    standalone: true,
    imports: [CommonModule, MatButtonModule, MatIconModule, MatTooltipModule],
    template: `
        <button mat-icon-button color="primary" aria-label="Download" matTooltip="Save" [disabled]="!params.that.dirtyRows.has(params.data?.id)" (click)="params.that.saveDirty()">
            <mat-icon>save</mat-icon>
        </button>
        <button mat-icon-button color="primary" aria-label="Evaluate" matTooltip="Evaluate" (click)="triggerEvaluation()">
            <mat-icon>science</mat-icon>
        </button>
        <button mat-icon-button color="primary" aria-label="Download" matTooltip="Download" (click)="downloadPDF(params)">
            <mat-icon>file_download</mat-icon>
        </button>
        <button mat-icon-button color="warn" aria-label="Delete" matTooltip="Delete" (click)="triggerDeletionDialog()">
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

    private httpDownloadReportSubscription: Subscription;

    constructor(private httpService: HttpService, private toastr: ToastrService){}

    triggerEvaluation(): void {
        this.params.that.evaluateReprots([{...this.params.data}]);
    }

    triggerDeletionDialog(): void {
        console.log("triggering...");
        this.params.that.openDeleteConfirmationDialog([{...this.params.data}])
    }

    downloadPDF(params): void {
        this.httpDownloadReportSubscription = this.httpService.downloadReport(params?.data?.id).subscribe((blob) => {
            const a = document.createElement('a');
            const objectUrl = URL.createObjectURL(blob);
            a.href = objectUrl;
            a.download = params?.data?.name;
            a.click();
            URL.revokeObjectURL(objectUrl);
            this.toastr.success(`Your PDF has been downloaded.`, 'Success');
        });
    }

    ngOnDestroy(): void {
        if(this.httpDownloadReportSubscription) this.httpDownloadReportSubscription.unsubscribe();
    }
}
   