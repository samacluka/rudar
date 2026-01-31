import { Component, ElementRef } from '@angular/core';
import { IFilterAngularComp } from 'ag-grid-angular';
import { IDoesFilterPassParams, IFilterParams, IAfterGuiAttachedParams } from 'ag-grid-community';

@Component({
  template: `
    <div class="ag-custom-component-popup">
      <div class="ag-filter-header-container">
        <div class="ag-filter-header">Filter</div>
      </div>
      <div class="ag-filter-body">
        <div class="ag-filter-option" 
             (click)="selectOption('all')" 
             [class.ag-filter-option-selected]="isOptionSelected('all')"
             tabindex="0"
             (keydown.enter)="selectOption('all')"
             (keydown.space)="selectOption('all'); $event.preventDefault()">
          <div class="ag-filter-checkbox">&nbsp;</div>
          <span class="ag-filter-value">None</span>
        </div>
        <div class="ag-filter-option" 
             (click)="selectOption('equals', true)" 
             [class.ag-filter-option-selected]="isOptionSelected('equals', true)"
             tabindex="0"
             (keydown.enter)="selectOption('equals', true)"
             (keydown.space)="selectOption('equals', true); $event.preventDefault()">
          <div class="ag-filter-checkbox">✓</div>
          <span class="ag-filter-value">True</span>
        </div>
        <div class="ag-filter-option" 
             (click)="selectOption('equals', false)" 
             [class.ag-filter-option-selected]="isOptionSelected('equals', false)"
             tabindex="0"
             (keydown.enter)="selectOption('equals', false)"
             (keydown.space)="selectOption('equals', false); $event.preventDefault()">
          <div class="ag-filter-checkbox">✗</div>
          <span class="ag-filter-value">False</span>
        </div>
        <div class="ag-filter-option" 
             (click)="selectOption('blank')" 
             [class.ag-filter-option-selected]="isOptionSelected('blank')"
             tabindex="0"
             (keydown.enter)="selectOption('blank')"
             (keydown.space)="selectOption('blank'); $event.preventDefault()">
          <div class="ag-filter-checkbox">○</div>
          <span class="ag-filter-value">Neither</span>
        </div>
        <div class="ag-filter-option" 
             (click)="selectOption('notBlank')" 
             [class.ag-filter-option-selected]="isOptionSelected('notBlank')"
             tabindex="0"
             (keydown.enter)="selectOption('notBlank')"
             (keydown.space)="selectOption('notBlank'); $event.preventDefault()">
          <div class="ag-filter-checkbox">●</div>
          <span class="ag-filter-value">Either</span>
        </div>
      </div>
    </div>
  `,
  styles: `
    .ag-custom-component-popup {
      background: white;
      border: 1px solid #d9d9d9;
      border-radius: 3px;
      min-width: 160px;
      box-shadow: 0 2px 8px rgba(0,0,0,0.15);
    }
    .ag-filter-header-container {
      padding: 8px 12px;
      border-bottom: 1px solid #d9d9d9;
      background: #fafafa;
    }
    .ag-filter-header {
      font-weight: 600;
      font-size: 12px;
      color: #000000d9;
    }
    .ag-filter-body {
      padding: 4px 0;
    }
    .ag-filter-option {
      display: flex;
      align-items: center;
      padding: 4px 12px;
      cursor: pointer;
      font-size: 12px;
      height: 28px;
      outline: none;
    }
    .ag-filter-option:focus {
      background-color: #f0f0f0;
      box-shadow: inset 0 0 0 1px #1890ff;
    }
    .ag-filter-option:hover {
      background-color: #f5f5f5;
    }
    .ag-filter-option-selected {
      background-color: #e6f7ff;
      color: #1890ff;
    }
    .ag-filter-option-selected:hover {
      background-color: #d9eefd;
    }
    .ag-filter-checkbox {
      margin-right: 8px;
      font-size: 12px;
      width: 16px;
      text-align: center;
    }
    .ag-filter-value {
      flex: 1;
    }
  `
})
export class BooleanFilterComponent implements IFilterAngularComp {
  private params!: IFilterParams;
  private gui!: HTMLElement;
  private hidePopup!: () => void;

  private filterModel: {
    filterType?: string;
    type?: string;
    filter?: boolean;
    filterTo?: boolean;
  } | null = null;

  constructor(private elementRef: ElementRef) {
    this.gui = this.elementRef.nativeElement;
  }

  agInit(params: IFilterParams): void {
    this.params = params;
    
    const filterModel = params.api.getFilterModel();
    if (filterModel && filterModel[params.colDef.field as string]) {
      this.setModel(filterModel[params.colDef.field as string]);
    }
  }

  isFilterActive(): boolean {
    return this.filterModel !== null;
  }

  doesFilterPass(params: IDoesFilterPassParams): boolean {
    if (!this.isFilterActive()) {
      return true;
    }

    const cellValue = this.params.getValue(params.node);
    
    switch (this.filterModel?.type) {
      case 'equals':
        if (this.filterModel.filter === true) {
          return cellValue === true || cellValue === 1 || cellValue === 'true';
        } else if (this.filterModel.filter === false) {
          return cellValue === false || cellValue === 0 || cellValue === 'false';
        }
        return false;
        
      case 'notEquals':
        if (this.filterModel.filter === true) {
          return !(cellValue === true || cellValue === 1 || cellValue === 'true');
        } else if (this.filterModel.filter === false) {
          return !(cellValue === false || cellValue === 0 || cellValue === 'false');
        }
        return true;
        
      case 'blank':
        return cellValue === null || cellValue === undefined || cellValue === '';
        
      case 'notBlank':
        return !(cellValue === null || cellValue === undefined || cellValue === '');
        
      default:
        return true;
    }
  }

  getModel(): any {
    return this.filterModel;
  }

  setModel(model: any): void {
    if (!model) {
      this.filterModel = null;
      return;
    }
    
    if (model.filterType === 'boolean' && model.type) {
      this.filterModel = { ...model };
    } else if (model.option !== undefined) {
      const option = model.option;
      if (option === true) {
        this.filterModel = {
          filterType: 'boolean',
          type: 'equals',
          filter: true
        };
      } else if (option === false) {
        this.filterModel = {
          filterType: 'boolean',
          type: 'equals',
          filter: false
        };
      } else if (option === 'blank') {
        this.filterModel = {
          filterType: 'boolean',
          type: 'blank'
        };
      } else if (option === 'notBlank') {
        this.filterModel = {
          filterType: 'boolean',
          type: 'notBlank'
        };
      } else {
        this.filterModel = null;
      }
    } else if (model.type) {
      this.filterModel = {
        filterType: 'boolean',
        ...model
      };
    } else {
      this.filterModel = null;
    }
  }

  selectOption(type: string, filter?: boolean): void {
    if (type === 'all') {
      this.filterModel = null;
    } else {
      this.filterModel = {
        filterType: 'boolean',
        type: type,
        ...(filter !== undefined && { filter: filter })
      };
    }
    
    this.params.filterChangedCallback();
    
    this.closePopup();
  }

  isOptionSelected(type: string, filter?: boolean): boolean {
    if (type === 'all') {
      return this.filterModel === null;
    }
    
    if (!this.filterModel) {
      return false;
    }
    
    if (this.filterModel.type !== type) {
      return false;
    }
    
    // For equals/notEquals, also check the filter value
    if (type === 'equals' || type === 'notEquals') {
      return this.filterModel.filter === filter;
    }
    
    // For blank/notBlank, just the type matches
    return true;
  }

  afterGuiAttached(params?: IAfterGuiAttachedParams): void {
    if (params && params.hidePopup) {
      this.hidePopup = params.hidePopup;
    }
    
    this.setupFocus();
  }

  private setupFocus(): void {
    setTimeout(() => {
      // Focus the selected option
      let optionToFocus: HTMLElement | null = null;
      
      if (this.filterModel === null) {
        // "All" is selected
        optionToFocus = this.gui.querySelector('.ag-filter-option');
      } else if (this.filterModel.type === 'equals' && this.filterModel.filter === true) {
        // "True" is selected
        optionToFocus = this.gui.querySelectorAll('.ag-filter-option')[1] as HTMLElement;
      } else if (this.filterModel.type === 'equals' && this.filterModel.filter === false) {
        // "False" is selected
        optionToFocus = this.gui.querySelectorAll('.ag-filter-option')[2] as HTMLElement;
      } else if (this.filterModel.type === 'blank') {
        // "Blank" is selected
        optionToFocus = this.gui.querySelectorAll('.ag-filter-option')[3] as HTMLElement;
      } else if (this.filterModel.type === 'notBlank') {
        // "Not Blank" is selected
        optionToFocus = this.gui.querySelectorAll('.ag-filter-option')[4] as HTMLElement;
      }
      
      if (optionToFocus) {
        optionToFocus.focus();
      }
    });
  }

  private closePopup(): void {
    if (this.hidePopup && typeof this.hidePopup === 'function') {
      setTimeout(() => {
        this.hidePopup();
      });
    }
  }

  getGui(): HTMLElement {
    return this.gui;
  }

  destroy(): void {
    this.params = null as any;
    this.hidePopup = null as any;
    this.filterModel = null;
  }
}