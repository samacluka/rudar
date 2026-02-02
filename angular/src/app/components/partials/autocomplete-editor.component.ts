import { Component, ViewChild, ElementRef } from '@angular/core';
import { AgEditorComponent } from 'ag-grid-angular';
import { ICellEditorParams } from 'ag-grid-community';
import { MatAutocompleteModule, MatAutocompleteTrigger } from '@angular/material/autocomplete';
import { FormControl, ReactiveFormsModule } from '@angular/forms';
import { Observable } from 'rxjs';
import { map, startWith } from 'rxjs/operators';
import { MatCheckboxModule } from '@angular/material/checkbox';
import { CommonModule } from '@angular/common';
import { MatInputModule } from '@angular/material/input';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatOptionSelectionChange } from '@angular/material/core';
import { MatDividerModule } from '@angular/material/divider';

@Component({
    imports: [CommonModule, MatAutocompleteModule, MatCheckboxModule, MatInputModule, ReactiveFormsModule, MatFormFieldModule, MatDividerModule],
    template: `
    <div class="container">
      <input matInput
        [matAutocomplete]="auto"
        [formControl]="searchControl"
        (keydown)="onKeyDown($event)"
        #input
        >
        <mat-autocomplete #auto="matAutocomplete" (optionSelected)="onOptionSelected($event)">

          @if (allowNull && !multiple) {
            <mat-option [value]="undefined">
              <div class="option-container">
                <span>{{nullDisplayText}}</span>
              </div>
            </mat-option>
            <mat-divider></mat-divider>
          }
          
          @if (getGroup) {
            @for (group of filteredGroups | async; track group) {
              <mat-optgroup [label]="group.name">
                @for (option of group.options; track option) {
                  <mat-option [value]="getKey(option)" [disabled]="isDisabled(option)">
                    <div class="option-container">
                      @if (multiple) {
                        <mat-checkbox
                          [checked]="isSelected(option)"
                          [disabled]="isDisabled(option)"
                          (click)="$event.stopPropagation(); toggleSelection(getKey(option))"
                        ></mat-checkbox>
                      }
                      <span>{{getDisp(option)}}</span>
                    </div>
                  </mat-option>
                }
              </mat-optgroup>
            }
          }
    
          @else {
            @for (option of filteredOptions | async; track option) {
              <mat-option [value]="getKey(option)" [disabled]="isDisabled(option)">
                <div class="option-container">
                  @if (multiple) {
                    <mat-checkbox
                      [checked]="isSelected(option)"
                      [disabled]="isDisabled(option)"
                      (click)="$event.stopPropagation(); toggleSelection(getKey(option))"
                    ></mat-checkbox>
                  }
                  <span>{{getDisp(option)}}</span>
                </div>
              </mat-option>
            }
          }
        </mat-autocomplete>
      </div>
    `,
    styles: `
      .container { width: 100%; height: 100% }
      .option-container { display: flex; align-items: center }
      input { width: 100%; height: 100% }
      mat-divider { margin: 4px 0 }
    `
})
export class AutocompleteEditorComponent implements AgEditorComponent {
  params: ICellEditorParams;
  options: any[] = [];
  multiple: boolean = false;
  selectedKeys: Set<any> = new Set();
  disabledKeys: Set<any> = new Set();
  
  allowNull: boolean = false;
  nullDisplayText: string = '(None)';

  getKey: (option: any) => any;
  getDisp: (option: any) => any;
  getGroup: (option: any) => any;
  
  searchControl = new FormControl();
  filteredOptions!: Observable<any[]>;
  filteredGroups!: Observable<any[]>;
  
  @ViewChild('input') input!: ElementRef;
  @ViewChild(MatAutocompleteTrigger) autocompleteTrigger!: MatAutocompleteTrigger;

  agInit(params: any): void {
    this.params = params as ICellEditorParams;
    this.options = params.getOptions?.() || [];
    this.multiple = params.multiple || false;
    this.disabledKeys = new Set(params.getDisabledKeys?.(params.node) || []);
    
    this.getKey = params.getKey;
    this.getDisp = params.getDisp;
    this.getGroup = params.getGroup;
    
    this.allowNull = params.allowNull || false;
    this.nullDisplayText = params.nullDisplayText || '(None)';
    
    let keys = this.multiple ? params.value : [params.value];
    keys = (keys ?? []).filter(k => k !== undefined && k !== null);
    this.selectedKeys = new Set(keys);

    this.setupFiltering();
  }

  ngAfterViewInit() {
    this.autocompleteTrigger.panelClosingActions.subscribe((e: MatOptionSelectionChange | null) => {
      if (this.multiple) {
        // Check if the closing event is from a user selecting an option
        if (e?.isUserInput) {
          // Keep the panel open for multiple selections
          setTimeout(() => this.autocompleteTrigger.openPanel());
        }
        return;
      }
      
      // For single selection, close the panel and stop editing
      else if (!e?.isUserInput){
        this.close();
      }
    });
  }

  getValue(): any {
    const values = Array.from(this.selectedKeys);

    if (this.multiple) {
      return values;
    } else {
      return values.length > 0 ? values[0] : null;
    }
  }

  private setupFiltering() {
    if (this.getGroup) {
      // Grouped filtering logic
      this.filteredGroups = this.searchControl.valueChanges.pipe(
        startWith(''),
        map(value => this.filterGrouped(value))
      );
    } else {
      // Non-grouped filtering logic
      this.filteredOptions = this.searchControl.valueChanges.pipe(
        startWith(''),
        map(value => this.filterUngrouped(value))
      );
    }
  }

  private filterGrouped(search: string): any[] {
    const filterValue = `${search}`.toLowerCase();
    const groups = new Map<string, any[]>();

    this.options.forEach(option => {
      if (this.getDisp(option).toLowerCase().includes(filterValue)) {
        const groupKey = this.getGroup(option) ?? 'Ungrouped';
        if (!groups.has(groupKey)) groups.set(groupKey, []);
        groups.get(groupKey)?.push(option);
      }
    });

    return Array.from(groups).map(([name, options]) => ({ name, options }));
  }

  private filterUngrouped(search: string): any[] {
    const filterValue = `${search}`.toLowerCase();
    return this.options.filter(option => 
      this.getDisp(option).toLowerCase().includes(filterValue)
    );
  }

  isSelected(key: any, isKey: boolean = false): boolean {
    if (!isKey) key = this.getKey(key);
    return this.selectedKeys.has(key);
  }

  isDisabled(key: any, isKey: boolean = false): boolean {
    if (!isKey) key = this.getKey(key);
    return this.disabledKeys.has(key);
  }

  toggleSelection(key: any): void {
    if (!this.multiple || this.isDisabled(key, true)) return;

    if (this.selectedKeys.has(key)) {
        this.selectedKeys.delete(key);
    } else {
        this.selectedKeys.add(key);
    }
  }

  onOptionSelected(event: any): void {
    if (this.multiple) {
        this.searchControl.setValue('');
        this.toggleSelection(event.option.value);
        this.input.nativeElement.focus();
        event.option.deselect();
    } else {
      this.selectedKeys.clear();
      if(event.option.value !== null) this.selectedKeys.add(event.option.value);
      this.params.stopEditing();
    }
  }

  onKeyDown(event: KeyboardEvent): void {
    if (event.key === 'Enter' && !this.autocompleteTrigger.panelOpen) {
      this.close();
    } else if (event.key === 'Escape') {
      this.close();
    } else if (event.key === 'Delete' || event.key === 'Backspace') {
      if (!this.multiple && this.allowNull) {
        this.selectedKeys.clear();
      }
    }
  }

  close(): void {
    this.params.stopEditing();
  }
}