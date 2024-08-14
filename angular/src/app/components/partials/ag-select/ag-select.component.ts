import { CommonModule } from "@angular/common";
import { AfterViewInit, Component, ViewChild } from "@angular/core";
import { ICellEditorParams } from "ag-grid-community";
import { ICellEditorAngularComp } from "ag-grid-angular";
import { MatFormFieldModule } from "@angular/material/form-field";
import { MatSelect, MatSelectChange, MatSelectModule } from "@angular/material/select";

@Component({
    standalone: true,
    imports: [CommonModule, MatFormFieldModule, MatSelectModule],
    templateUrl: './ag-select.component.html',
    styleUrls: ['./ag-select.component.scss']
})
export class AgSelectComponent implements ICellEditorAngularComp, AfterViewInit  {
    @ViewChild('select') select: MatSelect;

    public params: any;

    public options: any[];
    public selected: any;
    public multiple: boolean = false;
    public disabledKeys: any[];

    agInit(params: ICellEditorParams): void {
        this.params = params;
        
        this.options = this.params?.getOptions?.call(this.params?.that) ?? [];
        this.selected = params?.value;
        this.multiple = this.params?.multiple ?? false;
        this.disabledKeys = this.params?.getDisabled?.call(this.params?.that, params.node) ?? [];
    }

    ngAfterViewInit() {
        setTimeout(() => {
            this.select.focus();
        });
    }

    getValue(): any {
        return this.selected;
    }

    refresh(params: ICellEditorParams): boolean {
        this.params = params;

        this.options = this.params?.getOptions?.call(this.params?.that) ?? [];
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

        let data = this.params?.data;
        data[this.params?.colDef?.field] = this.selected;
        this.params?.api.applyTransaction({ update: [data] });
    }

    onOpenedChange(open: boolean) {
        if(!open){
            const suppressNavigateAfterEdit = true;
            this.params?.stopEditing(suppressNavigateAfterEdit);
        }
    }
}
   