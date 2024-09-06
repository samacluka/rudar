import { CommonModule } from '@angular/common';
import { Component, Inject, OnInit } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MAT_DIALOG_DATA, MatDialogModule, MatDialogRef } from '@angular/material/dialog';
import { MatIconModule } from '@angular/material/icon';
import { Subscription } from 'rxjs';
import { HttpService } from '../../../../services/http.service';
import { Parameter, Prompt, Report } from '../../../../models';
import { MatListModule } from '@angular/material/list';
import { MatCheckboxChange, MatCheckboxModule } from '@angular/material/checkbox';
import { ToastrService } from 'ngx-toastr';

@Component({
  selector: 'app-prompt-select-dialog',
  standalone: true,
  imports: [CommonModule, MatDialogModule, MatButtonModule, MatIconModule, MatListModule, MatCheckboxModule],
  templateUrl: './prompt-select-dialog.component.html',
  styleUrl: './prompt-select-dialog.component.scss'
})
export class PromptSelectDialogComponent implements OnInit {

  selectedPromptIds: Set<number> = new Set();
  prompts: Prompt[];
  parametersMap: Map<number, Parameter>;

  httpGetPromptsSubscription: Subscription;
  httpRunSelectedPromptsSubscription: Subscription;
  httpRunFilteredPromptsSubscription: Subscription;

  constructor(private httpService: HttpService, private toastr: ToastrService, public dialogRef: MatDialogRef<PromptSelectDialogComponent>, @Inject(MAT_DIALOG_DATA) public data: any) {
    this.parametersMap = new Map( data.parameters?.map(p => [p.id, p]) );
  }

  ngOnInit(): void {
    this.httpGetPromptsSubscription = this.httpService.getPromptList().subscribe((prompts) => {
      this.prompts = prompts;
    });
  }

  toggleCheckbox(event: MatCheckboxChange, id: number): void {
    if(event.checked){
      this.selectedPromptIds.add(id);
    } else {
      this.selectedPromptIds.delete(id);
    }
  }

  dispParameters(parameterIds: number[]){
    return parameterIds.map(id => this.parametersMap?.get(id)?.displayName).join(' | ');
  }

  runSelected(): void {
    this.httpRunSelectedPromptsSubscription = this.httpService.runSelectedReportsAgainstPrompts([...this.selectedPromptIds], this.data.selectedReports).subscribe((reports: Report[]) => {
      if(reports.length){
        this.data.that.applyGridTransaction.call(this.data.that, {update: reports})
        this.toastr.success(`The selected reports where queued for prompting. Refresh periodically to see the results.`);
      }
      else {
        this.toastr.error(`There was a problem while queueing the selected reports for prompting`);
      }
      this.dialogRef.close();
    });
  }

  runFiltered(): void {
    this.httpRunFilteredPromptsSubscription = this.httpService.runFilteredReportsAgainstPrompts([...this.selectedPromptIds], this.data.listQuery).subscribe(() => {
      this.toastr.success('Reports successfully queued for prompting');
      this.dialogRef.close();
    });
  }

  ngOnDestroy(): void {
    if(this.httpGetPromptsSubscription) this.httpGetPromptsSubscription.unsubscribe();
  }


}
