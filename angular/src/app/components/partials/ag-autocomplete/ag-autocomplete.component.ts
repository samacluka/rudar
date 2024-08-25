import { CommonModule } from "@angular/common";
import { COMMA, ENTER } from '@angular/cdk/keycodes';
import { AfterViewInit, Component, ElementRef, ViewChild } from "@angular/core";
import { ICellEditorParams } from "ag-grid-community";
import { ICellEditorAngularComp } from "ag-grid-angular";
import { MatFormFieldModule } from "@angular/material/form-field";
import { MatAutocompleteModule, MatAutocompleteSelectedEvent } from "@angular/material/autocomplete"
import { MatChipsModule, MatChipInputEvent } from "@angular/material/chips"
import { FormControl, ReactiveFormsModule } from "@angular/forms";
import { Observable, of } from "rxjs";
import { startWith, switchMap } from 'rxjs/operators';
import { MatInputModule } from "@angular/material/input";
import { MatIconModule } from "@angular/material/icon";
import { StaticService } from "../../../services/static.service";

@Component({
    standalone: true,
    imports: [CommonModule, MatAutocompleteModule, MatChipsModule, MatInputModule, ReactiveFormsModule, MatFormFieldModule, MatIconModule],
    templateUrl: './ag-autocomplete.component.html',
    styleUrls: ['./ag-autocomplete.component.scss']
})
export class AgAutocompleteComponent implements ICellEditorAngularComp, AfterViewInit  {
    @ViewChild('inputElement', { static: false }) inputElement!: ElementRef<HTMLInputElement>;

    params: any;

    groupField: string;
    groupedOptions: any;
    filteredGroupKeys: Observable<string[]>;

    allOptions: any[] = [];
    dispMap: Map<any, any>;
    keyMap: Map<any, any>;

    selectedOption: number; // multiple = false
    selectedOptions: number[] = []; // multiple = true

    disabledKeys: any[] = [];

    multiple: boolean = false;

    formControl = new FormControl('');
    filteredOptions: Observable<any>;

    separatorKeysCodes: number[] = [ENTER, COMMA];

    constructor() {
        if(this.groupField){
            this.filteredGroupKeys = this.formControl.valueChanges.pipe(
                startWith(null),
                switchMap(searchKey => {
                    if (!this.allOptions.length) {
                      return of([]);
                    }
                    const opts = searchKey ? this._filter(searchKey) : this.allOptions.slice();
                    this.groupedOptions = StaticService.groupBy(opts, this.groupField);
                    return of(Object.keys(this.groupedOptions))
                  })
                );
        }
        else{
            this.filteredOptions = this.formControl.valueChanges.pipe(
                startWith(null),
                switchMap(searchKey => {
                    if (!this.allOptions.length) {
                      return of([]);
                    }
                    return of(searchKey ? this._filter(searchKey) : this.allOptions.slice());
                  })
                );
        }
    }

    /* ********************************************* */

    agInit(params: ICellEditorParams): void {
        this.setGlobals(params);
    }

    ngAfterViewInit() {
        setTimeout(() => {
            this.inputElement.nativeElement.focus();
        });
    }

    getValue(): any {
        return this.multiple ? this.selectedOptions : this.selectedOption;
    }

    refresh(params: ICellEditorParams): boolean {
        this.setGlobals(params);
        return true;
    }

    setGlobals(params: ICellEditorParams) {
        this.params = params;
        
        this.allOptions = this.params?.getOptions?.call(this.params?.that) ?? [];
        this.dispMap = new Map( this.allOptions.map(o => [this.getKey(o), this.getDisp(o)]) );
        this.keyMap = new Map( this.allOptions.map(o => [this.getDisp(o), this.getKey(o)]) );

        if(this.params.groupField){
            this.groupField = this.params.groupField;
            this.groupedOptions = StaticService.groupBy(this.allOptions, this.params.groupField);
        }

        const selectedIds = Array.isArray(params?.value) ? params.value : [params.value];
        this.selectedOptions = selectedIds.map(id => (id instanceof Object) ? this.getKey(id) : id);
        this.selectedOption = selectedIds.length > 0 ? selectedIds[0] : null;

        this.multiple = this.params?.multiple ?? false;
        this.disabledKeys = this.params?.getDisabled?.call(this.params?.that, params.node) ?? [];

        if (!this.multiple && this.selectedOption != null) {
            this.formControl.setValue(this.dispMap.get(this.selectedOption));
        } else {
            this.formControl.setValue('');
        }
    }

    /* ********************************************* */

    getKey(option: any){
        if(option == null) return null;
        return option[this.params?.keyField] ?? option ?? null;
    }

    getDisp(option: any){
        if(option == null) return '';
        return option[this.params?.dispField] ?? option[this.params?.keyField] ?? option;
    }

    add(event: MatChipInputEvent): void {
        const value = (event.value || '').trim();
        const optionId = this.keyMap.get(value);
        if (optionId && !this.selectedOptions.includes(optionId)) {
            this.selectedOptions.push(optionId);
        }
        event.chipInput.inputElement.value = '';
        this.formControl.setValue(null);
    }

    remove(key: number): void {
        const index = this.selectedOptions.indexOf(key);
        if (index >= 0) {
            this.selectedOptions.splice(index, 1);
        }
    }

    onSelect(event: MatAutocompleteSelectedEvent): void {
        const selectedId = event.option.value;
        if (this.multiple) {
            if (!this.selectedOptions.includes(selectedId)) {
                this.selectedOptions.push(selectedId);
                this.formControl.setValue(null);
            }
        } else {
            if (this.selectedOption !== selectedId) {
                this.selectedOption = selectedId;
                this.formControl.setValue(this.dispMap.get(selectedId));
            }
        }
    }


    private _filter(searchKey: string): any[] {
        searchKey = searchKey.toLowerCase();
        return this.allOptions.filter(option => this.getDisp(option)?.toLowerCase().includes(searchKey));
    }
}
   