import { CellClassParams, IRowNode, ValueSetterParams } from "ag-grid-community";
import { BaseEditableListOrderNumberComponent } from "../base/base-editable-list-order-number.component";
import { ToastrService } from "ngx-toastr";
import { MatDialog } from "@angular/material/dialog";
import { BreakpointObserver } from "@angular/cdk/layout";
import { ChangeDetectorRef, Component, Input } from "@angular/core";
import { CommonModule } from "@angular/common";
import { BehaviorSubject, Observable, Subscription } from "rxjs";
import { UOM } from "../../models";

export interface UOMPlusMap {
    uoms: UOM[]
    uomMap: Map<number, string> 
}

@Component({
    template: '',
    standalone: true,
    imports: [CommonModule]
})
export abstract class BaseMathComponent<T extends { id: number, variableName: string, orderNumber: number }> extends BaseEditableListOrderNumberComponent<T> {

    @Input() uom$: Observable<UOMPlusMap>;
    protected uoms: UOM[];
    protected uomMap: Map<number, string>;
    protected uomMapBuilt: boolean = false;
    private uomSubscription: Subscription;

    duplicates: string[];
    hasDuplicates: boolean;

    @Input() duplicate$: Observable<string[]>;
    private duplicatesSubscription: Subscription;

    private variableNameChangeSubject = new BehaviorSubject<string[]>([]);
    public get variableNameChange(): Observable<string[]> {
        return this.variableNameChangeSubject.asObservable();
    }

    constructor(protected cdr: ChangeDetectorRef, toastr: ToastrService, dialog: MatDialog, breakpointObserver: BreakpointObserver) {
        super(toastr, dialog, breakpointObserver);
    }

    public ngOnInit(): void {
        this.getListData();

        this.duplicatesSubscription = this.duplicate$.subscribe((duplicates: string[]) => {
            this.duplicates = duplicates;
            this.duplicityCheck();
        });

        this.uomSubscription = this.uom$.subscribe((uomPlusMap: UOMPlusMap) => {
            this.uoms = uomPlusMap.uoms;
            this.uomMap = uomPlusMap.uomMap;
            setTimeout(() => this.uomMapBuilt = true);
        });
    }

    protected emitVariableNames(): void {
        let variableNames: string[] = [];
        if(this.gridApi){
            this.gridApi.forEachNode((node, i) => variableNames.push(node.data.variableName));
        } else {
            variableNames = this.listData.map(ld => ld.variableName);
        }
        this.variableNameChangeSubject.next(variableNames);
    }

    protected areVarsAvailable(expression: string, availableVars: string[]): boolean {
        if(expression?.trim().length === 0) return true;
        const usedVars: string[] = this.getVariables(expression);
        return this.isSubset(availableVars, usedVars);
    }

    protected variableNameValueSetter(params: ValueSetterParams): boolean {
        let newValue = params.newValue;
        if(!this.isValidVariableName(newValue)) {
          this.toastr.error('Variable names must only contain letters, numbers, and underscores');
          newValue = this.removeAndCamelCase(newValue);
        }
        params.data.variableName = newValue;
        this.syncListData();
        return newValue !== params.oldValue;
    }

    protected variableNameCellStyles(params: CellClassParams): {[key: string]: string} {
        if (this.duplicates.includes(params.data.variableName)) {
            return {'border-color': 'red'};
        }
        return {'border-color': ''};
    }
    
    protected duplicityCheck(){
        let variableNames: string[] = [];
        this.gridApi?.forEachNode((rowNode: IRowNode) => variableNames.push(rowNode.data.variableName));
        this.hasDuplicates = this.anyDuplicates(this.duplicates, variableNames);
        this.cdr.detectChanges();
        setTimeout(() => this.gridApi?.refreshCells({ force: true, columns: ['variableNames'] }), 0);
    }
    
    private getVariables(expression: string): string[] {
        const regex = /\$([a-zA-Z0-9_]+)/g;
        let match: RegExpExecArray | null;
        const results: string[] = [];
    
        while ((match = regex.exec(expression)) !== null) {
            results.push(match[1]);
        }
    
        return results;
    }
    
    private isSubset<T>(larger: T[], smaller: T[]): boolean {
        if(larger === undefined || larger === null || smaller === undefined || smaller === null) return false;
        return smaller.every(e => larger.includes(e));
    }
    
    private isValidVariableName(str: string) {
        const regex = /^[a-zA-Z0-9_]+$/;
        return regex.test(str);
    }
    
    private removeAndCamelCase(str: string) {
        return str?.replace(/[^a-zA-Z0-9\s]/g, '')
            .trim()
            .split(/\s+/)
            .map((word, index) => {
                if (index === 0) {
                    return word.toLowerCase();
                }
                return word.charAt(0).toUpperCase() + word.slice(1).toLowerCase();
            })
            .join('');
    }
    
    private anyDuplicates(duplicates: string[], variableNames: string[]): boolean {
        if(!duplicates?.length || !variableNames?.length) return false;
        return duplicates.some(e => variableNames.includes(e));
    }

    override ngOnDestroy(): void {
        super.ngOnDestroy();
        if(this.duplicatesSubscription) this.duplicatesSubscription.unsubscribe();
        if(this.uomSubscription) this.uomSubscription.unsubscribe();
    }

}