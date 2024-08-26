import { CommonModule } from "@angular/common";
import { Component } from "@angular/core";
import { MatButtonModule } from "@angular/material/button";
import { MatIconModule } from "@angular/material/icon";
import { ICellRendererAngularComp } from "ag-grid-angular";
import { HttpService } from "../../../../services/http.service";
import { ToastrService } from "ngx-toastr";
import { Subscription } from "rxjs";

@Component({
    standalone: true,
    imports: [CommonModule, MatButtonModule, MatIconModule],
    template: `
        <button mat-icon-button color="primary" aria-label="Download" title="Download" (click)="downloadPDF(params)">
            <mat-icon>file_download</mat-icon>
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

    private httpDownloadReportSubscription: Subscription;

    constructor(private httpService: HttpService, private toastr: ToastrService){}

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
   