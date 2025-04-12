import { CommonModule } from "@angular/common";
import { AfterViewInit, Component, ElementRef, ViewChild } from "@angular/core";
import { ICellEditorParams } from "ag-grid-community";
import { ICellEditorAngularComp } from "ag-grid-angular";
import { MatFormFieldModule } from "@angular/material/form-field";
import { MatAutocompleteModule, MatAutocompleteSelectedEvent } from "@angular/material/autocomplete"
import { FormControl, ReactiveFormsModule } from "@angular/forms";
import { Observable, of } from "rxjs";
import { startWith, switchMap } from 'rxjs/operators';
import { MatInputModule } from "@angular/material/input";
import { StaticService } from "../../../services/static.service";

@Component({
    standalone: true,
    imports: [CommonModule, MatAutocompleteModule, MatInputModule, ReactiveFormsModule, MatFormFieldModule],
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
    filteredOptions: Observable<any[]>;
    dispMap: Map<any, any>;
    keyMap: Map<any, any>;

    selectedOption: number;

    disabledKeys: any[] = [];

    formControl = new FormControl('');

    constructor() {}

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
        return this.selectedOption;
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
        
        this.disabledKeys = this.params?.getDisabled?.call(this.params?.that, params.node) ?? [];
        
        this.selectedOption = params.value ?? null;
        if (this.selectedOption != null) {
            this.formControl.setValue(this.dispMap.get(this.selectedOption));
        } else {
            this.formControl.setValue('');
        }

        if(!this.filteredGroupKeys && !this.filteredOptions){
            if(this.groupField){
                this.filteredGroupKeys = this.formControl.valueChanges.pipe(
                    startWith(null),
                    switchMap(searchKey => {
                        if (!this.allOptions.length) return of([]);
                        const opts = searchKey ? this._filter(searchKey) : this.allOptions.slice();
                        this.groupedOptions = StaticService.groupBy(opts, this.groupField);
                        return of(Object.keys(this.groupedOptions));
                    })
                );
            }
            else {
                this.filteredOptions = this.formControl.valueChanges.pipe(
                    startWith(null),
                    switchMap(searchKey => {
                        if (!this.allOptions.length) return of([]);
                        const opts = searchKey ? this._filter(searchKey) : this.allOptions.slice();
                        return of(opts);
                    })
                );
            }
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

    onSelect(event: MatAutocompleteSelectedEvent): void {
        const selectedId = event.option.value;
        if (this.selectedOption !== selectedId) {
            this.selectedOption = selectedId;
            this.formControl.setValue(this.dispMap.get(selectedId));
        }
    }


    private _filter(searchKey: string): any[] {
        if(!searchKey) return this.allOptions;
        searchKey = `${searchKey}`.toLowerCase();
        return this.allOptions.filter(option => this.getDisp(option)?.toLowerCase().includes(searchKey));
    }
}
   