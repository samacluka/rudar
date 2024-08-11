import { CommonModule } from "@angular/common";
import { Component, ElementRef, ViewChild } from "@angular/core";
import { ICellEditorParams } from "ag-grid-community";
import { ICellEditorAngularComp } from "ag-grid-angular";
import { MatFormFieldModule } from "@angular/material/form-field";
import { MatSelectChange, MatSelectModule } from "@angular/material/select";

@Component({
    standalone: true,
    imports: [CommonModule, MatFormFieldModule, MatSelectModule],
    templateUrl: './ag-select.component.html',
    styleUrl: './ag-select.component.scss'
})
export class AgSelectComponent implements ICellEditorAngularComp  {
    @ViewChild('multiSelect', { static: false }) multiSelect: ElementRef;

    public params: any;

    public options: any[];
    public selected: any;
    public multiple: boolean = false;

    agInit(params: ICellEditorParams): void {
        this.params = params;
        
        this.options = this.params?.getOptions.call(this.params?.that) ?? [];
        this.selected = params?.value;
        this.multiple = this.params?.multiple ?? false;
    }

    getValue(): any {
        return this.selected;
    }

    refresh(params: ICellEditorParams): boolean {
        this.params = params;

        this.options = this.params?.getOptions.call(this.params?.that) ?? [];
        this.selected = params?.value;
        this.multiple = this.params?.multiple ?? false;

        return true;
    }    

    /*******/

    getKey(option: any){
        if(option == null) return null;
        return option[this.params?.keyField] ?? option ?? null;
    }

    getDisp(option: any){
        if(option == null) return '';
        return option[this.params?.dispField] ?? option[this.params?.keyField] ?? option;
    }

    onSelectionChange(event: MatSelectChange) {
        this.selected = event.value;
    }
}
   