import { CommonModule } from '@angular/common';
import { Component, Input } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { MatButtonModule } from '@angular/material/button';
import { MatFormFieldModule } from '@angular/material/form-field';
import {MatDatepickerModule} from '@angular/material/datepicker';
import { MatIconModule } from '@angular/material/icon';
import { MatInputModule } from '@angular/material/input';
import { DATA_TYPE, ReportParameter, Report, Parameter, UOM, Prompt } from '../../../../models';
import {provideNativeDateAdapter} from '@angular/material/core';
import { MatSelectModule } from '@angular/material/select';
import { Subscription } from 'rxjs';
import { HttpService } from '../../../../services/http.service';
import { ToastrService } from 'ngx-toastr';
import { MatTooltipModule } from '@angular/material/tooltip';

@Component({
  selector: 'app-report-parameter-edit',
  standalone: true,
  providers: [provideNativeDateAdapter()],
  imports: [CommonModule, MatButtonModule, MatIconModule, FormsModule, MatFormFieldModule, MatInputModule, MatDatepickerModule, MatSelectModule, MatTooltipModule],
  templateUrl: './report-parameter-edit.component.html',
  styleUrl: './report-parameter-edit.component.scss'
})
export class ReportParameterEditComponent {

  editting: boolean = false;

  @Input() report: Report;
  @Input() parameter: Parameter;
  @Input() prompt: Prompt;
  
  public uomSymbol: string;
  private _uom: UOM;
  @Input()
  get uom(): UOM {
    return this._uom;
  }
  set uom(uom: UOM) {
    this._uom = uom;
    this.uomSymbol = uom?.symbol ?? '';
  }

  private _reportParameter: ReportParameter;
  @Input()
  get reportParameter(): ReportParameter {
    return this._reportParameter;
  }
  set reportParameter(reportParameter: ReportParameter) {
    if(reportParameter){
      this._reportParameter = reportParameter;
    }
    else {
      this._reportParameter = {
        id: null,
        reportId: this.report?.id,
        parameterId: this.parameter?.id,
        promptId: this.prompt?.id,
        verified: true,
        dateValue: null,
        stringValue: null,
        numberValue: null,
        booleanValue: null
      } as ReportParameter;
    }
  }

  get value(): any {
    switch (this.parameter.dataTypeId) {
      case DATA_TYPE.DATE:
        return this.reportParameter.dateValue;
      case DATA_TYPE.STRING:
        return this.reportParameter.stringValue;
      case DATA_TYPE.NUMBER:
        return this.reportParameter.numberValue;
      case DATA_TYPE.BOOLEAN:
        return this.reportParameter.booleanValue;
      default:
        throw "Unexpected data type";
    }
  }
  set value(newValue: any){
    switch (this.parameter.dataTypeId) {
      case DATA_TYPE.DATE:
        this.reportParameter.dateValue = newValue;
        break;
      case DATA_TYPE.STRING:
        this.reportParameter.stringValue = newValue;
        break;
      case DATA_TYPE.NUMBER:
        this.reportParameter.numberValue = newValue;
        break;
      case DATA_TYPE.BOOLEAN:
        this.reportParameter.booleanValue = newValue;
        break;
      default:
        throw "Unexpected data type";
    }
  }

  private httpVerifyReportParameterSubscription: Subscription;
  private httpSaveReportParameterSubscription: Subscription;

  constructor(private httpService: HttpService, private toastr: ToastrService){}

  public isStringType = () => this.parameter.dataTypeId === DATA_TYPE.STRING;
  public isDateType = () => this.parameter.dataTypeId === DATA_TYPE.DATE;
  public isNumberType = () => this.parameter.dataTypeId === DATA_TYPE.NUMBER;
  public isBooleanType = () => this.parameter.dataTypeId === DATA_TYPE.BOOLEAN;

  formatDate(date: Date | string): string {
    date = new Date(date);
    if(!(date.getTime() > 0)) return '';
    const year: string = `${date.getFullYear()}`;
    const month: string = `${date.getMonth() + 1}`.padStart(2, '0');
    const day: string = `${date.getDate()}`.padStart(2, '0');
    return `${year}-${month}-${day}`;
  }

  toggleVerified(){
    this.reportParameter.verified = !this.reportParameter.verified;
    this.httpVerifyReportParameterSubscription = this.httpService.verifyReportParameter(this.reportParameter.id).subscribe({
      next: (success: boolean) => {
        if(success){
          this.toastr.success(`Successfully ${this.reportParameter.verified ? 'verified' : 'unverified'} ${this.parameter.displayName ?? ''}`, 'Success');
        }
        else {
          this.toastr.error(`Failed to ${this.reportParameter.verified ? 'verify' : 'unverify'} ${this.parameter.displayName ?? ''}`, 'Error');
          this.reportParameter.verified = !this.reportParameter.verified;
        }
      },
      error: () => {
        this.toastr.error(`Failed to ${this.reportParameter.verified ? 'verify' : 'unverify'} ${this.parameter.displayName ?? ''}`, 'Error');
        this.reportParameter.verified = !this.reportParameter.verified;
      }
    });
  }

  save(){
    this.httpSaveReportParameterSubscription = this.httpService.saveReportParameter([this.reportParameter]).subscribe((reportParameters: ReportParameter[]) => {
      if(reportParameters.length){
        this.reportParameter = reportParameters[0];
        this.toastr.success(`Successfully saved ${this.parameter.displayName ?? ''}`, 'Success');
      }
      else {
        this.toastr.error(`Failed to save ${this.parameter.displayName ?? ''}`, 'Error');
      }
    });
  }

  ngOnDestroy(): void {
    if(this.httpVerifyReportParameterSubscription) this.httpVerifyReportParameterSubscription.unsubscribe();
    if(this.httpSaveReportParameterSubscription) this.httpSaveReportParameterSubscription.unsubscribe();
  }

}
