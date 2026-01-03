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

@Component({
    selector: 'app-autocomplete-editor',
    imports: [CommonModule, MatAutocompleteModule, MatCheckboxModule, MatInputModule, ReactiveFormsModule, MatFormFieldModule],
    template: `
    <div class="container">
      <input matInput
        [matAutocomplete]="auto"
        [formControl]="searchControl"
        (keydown)="onKeyDown($event)"
        #input
        >
        <mat-autocomplete #auto="matAutocomplete" (optionSelected)="onOptionSelected($event)">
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
                          (click)="$event.stopPropagation(); toggleSelection(option)"
                        ></mat-checkbox>
                      }
                      <span>{{getDisp(option)}}</span>
                    </div>
                  </mat-option>
                }
              </mat-optgroup>
            }
          }
    
          @if (!getGroup) {
            @for (option of filteredOptions | async; track option) {
              <mat-option [value]="getKey(option)" [disabled]="isDisabled(option)">
                <div class="option-container">
                  @if (multiple) {
                    <mat-checkbox
                      [checked]="isSelected(option)"
                      [disabled]="isDisabled(option)"
                      (click)="$event.stopPropagation(); toggleSelection(option)"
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
    styles: [`
    .container { width: 100%; height: 100% }
    .option-container { display: flex; align-items: center }
    input { width: 100%; height: 100% }
  `]
})
export class AutocompleteEditorComponent implements AgEditorComponent {
  params: ICellEditorParams;
  options: any[] = [];
  multiple: boolean = false;
  selectedValues: any[] = [];
  disabledKeys: any[] = [];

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
    this.disabledKeys = params.getDisabledKeys?.(params.node) || [];
    
    this.getKey = params.getKey;
    this.getDisp = params.getDisp;
    this.getGroup = params.getGroup;
    
    let vals = this.multiple ? params.value : [params.value];
    vals = (vals ?? []).filter(v => !!v);
    this.selectedValues = [...vals];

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
    return this.multiple ? [...this.selectedValues] : this.selectedValues[0];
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

  isSelected(option: any): boolean {
    return this.selectedValues.includes(this.getKey(option));
  }

  isDisabled(option: any): boolean {
    return this.disabledKeys.includes(this.getKey(option));
  }

  toggleSelection(option: any): void {
    if (!this.multiple || this.isDisabled(option)) return;

    const index: number = this.selectedValues.findIndex(val => val === option.value);
    if (index >= 0) {
        this.selectedValues.splice(index, 1);
    } else {
        this.selectedValues.push(option.value);
    }
  }

  onOptionSelected(event: any): void {
    if (this.multiple) {
        this.searchControl.setValue('');
        this.toggleSelection(event.option);
        this.input.nativeElement.focus();
        event.option.deselect();
    } else {
        this.selectedValues = [event.option.value];
        this.params.stopEditing();
    }
  }

  onKeyDown(event: KeyboardEvent): void {
    if (event.key === 'Enter' && !this.autocompleteTrigger.panelOpen) {
      this.close();
    }
  }

  close(): void {
    this.params.stopEditing();
  }
}
