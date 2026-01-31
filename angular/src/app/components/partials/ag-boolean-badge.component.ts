import { Component } from '@angular/core';
import { ICellRendererAngularComp } from 'ag-grid-angular';
import { ICellRendererParams } from 'ag-grid-community';

interface BadgeParams {
  trueLabel?: string;
  falseLabel?: string;
  nullLabel?: string;
  trueColor?: string;
  falseColor?: string;
  nullColor?: string;
}

@Component({
  template: `
    <div class="badge" [style.background-color]="backgroundColor">
      {{ displayText }}
    </div>
  `,
  styles: `
    :host {
      display: flex;
      justify-content: center;
      align-items: center;
      height: 100%;
      width: 100%;
    }
    
    .badge {
      height: 75%;
      width: 75%;
      border-radius: 16px;
      display: inline-block;
      font-size: 12px;
      font-weight: 500;
      text-align: center;
      min-width: 40px;
      white-space: nowrap;
      color: white;

      display: flex;
      align-items: center;
      justify-content: center;
      line-height: 1;
    }
  `
})
export class AgBooleanBadgeComponent implements ICellRendererAngularComp {
  public value: boolean | null = null;
  public displayText: string = '';
  public backgroundColor: string = '';

  private trueLabel: string = 'Yes';
  private falseLabel: string = 'No';
  private nullLabel: string = 'N/A';
  private trueColor: string = '#22c55e'; 
  private falseColor: string = '#ef4444';
  private nullColor: string = '#6b7280'; 

  agInit(params: ICellRendererParams & BadgeParams): void {
    this.trueLabel = params.trueLabel ?? this.trueLabel;
    this.falseLabel = params.falseLabel ?? this.falseLabel;
    this.nullLabel = params.nullLabel ?? this.nullLabel;
    this.trueColor = params.trueColor ?? this.trueColor;
    this.falseColor = params.falseColor ?? this.falseColor;
    this.nullColor = params.nullColor ?? this.nullColor;
    
    this.refresh(params);
  }

  refresh(params: ICellRendererParams): boolean {
    this.value = this.getBooleanValue(params.value);
    
    if (this.value === true) {
      this.displayText = this.trueLabel;
      this.backgroundColor = this.trueColor;
    } else if (this.value === false) {
      this.displayText = this.falseLabel;
      this.backgroundColor = this.falseColor;
    } else {
      this.displayText = this.nullLabel;
      this.backgroundColor = this.nullColor;
    }
    
    return true;
  }

  private getBooleanValue(value: any): boolean | null {
    if (value === true || value === 'true' || value === 1 || value === '1') {
      return true;
    } else if (value === false || value === 'false' || value === 0 || value === '0') {
      return false;
    }
    return null;
  }
}