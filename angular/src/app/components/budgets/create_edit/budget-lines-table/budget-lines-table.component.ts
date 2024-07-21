import { Component, EventEmitter, Input, OnInit, Output } from '@angular/core';
import { BudgetLine } from '../../../../models';
import { AgGridAngular } from 'ag-grid-angular';
import { ICellRendererParams, GridApi, IRowNode, GridOptions } from 'ag-grid-community';
import { AgConfig } from './AgConfig';

@Component({
  selector: 'app-budget-lines-table',
  standalone: true,
  imports: [AgGridAngular],
  templateUrl: './budget-lines-table.component.html',
  styleUrl: './budget-lines-table.component.scss'
})
export class BudgetLinesTableComponent implements OnInit {

  @Input()
  budgetId: number;

  _lines: BudgetLine[];
  @Output() linesChange = new EventEmitter<BudgetLine[]>();
  @Input()
  public get lines(): BudgetLine[] {
    return this._lines;
  }
  public set lines(lines: BudgetLine[]) {
    this._lines = lines;
    this.linesChange.emit(lines);
    this.buildLineageMaps(lines);
  }

  private nextCreatedLineId: number;

  public parentsMap: Map<number, number>;
  public ancetryMap: Map<number, number[]>;
  public descendentsMap: Map<number, number[]>;
  public childrenMap: Map<number, number[]>;
  public lineTotalMap: Map<number, number> = new Map();

  private agConfig: AgConfig;
  public gridApi: GridApi;
  public gridOptions: GridOptions;

  constructor() {
    this.nextCreatedLineId = -1;
    this.agConfig = new AgConfig(this);
  }

  ngOnInit(): void {
    this.gridOptions = this.agConfig.getGridOptions();
  }

  private buildLineageMaps(budgetLines: BudgetLine[]): void {
    if(budgetLines === null || budgetLines === undefined) budgetLines = [];

    function buildAncestors(id: number, parentsMap: Map<number, number>): number[] {
      let parentId = parentsMap.get(id);
      
      if (parentId === null || parentId === undefined || parentId == 0) return [];
      
      let ancestorsArray = buildAncestors(parentId, parentsMap);
      ancestorsArray.push(parentId);
      return ancestorsArray;
    }

    function buildDescendants(id: number, childrenMap: Map<number, number[]>): number[] {
      let childrenIds: number[] = childrenMap.get(id);
      let descendentIds: number[] = [...childrenIds];

      if (childrenIds === null || childrenIds === undefined || childrenIds.length === 0) return [];

      for(const childId of childrenIds){
        descendentIds.push(...buildDescendants(childId, childrenMap));
      }

      return descendentIds;
    }

    // Create a maps
    const parentsMap = new Map<number, number>();
    const ancetryMap = new Map<number, number[]>();
    const descendentsMap = new Map<number, number[]>();
    const childrenMap = new Map<number, number[]>();
    const leafIds: number[] = [];

    // Initialize the maps
    for (const budgetLine of budgetLines) {
      parentsMap.set(budgetLine.id, budgetLine.parentId);

      ancetryMap.set(budgetLine.id, []);

      descendentsMap.set(budgetLine.id, []);

      if(childrenMap.get(budgetLine.id) === undefined) childrenMap.set(budgetLine.id, []);
      if(childrenMap.get(budgetLine.parentId) === undefined) childrenMap.set(budgetLine.parentId, []);
      childrenMap.get(budgetLine.parentId).push(budgetLine.id);
    }

    for (const budgetLine of budgetLines) {
      ancetryMap.get(budgetLine.id)?.push(...buildAncestors(budgetLine.id, parentsMap));
      descendentsMap.get(budgetLine.id)?.push(...buildDescendants(budgetLine.id, childrenMap));

      if(!childrenMap.get(budgetLine.id)?.length){
        budgetLine.lineTotal = budgetLine.rate * budgetLine.quantity;
        this.setLineTotal(budgetLine.id, budgetLine.lineTotal);
        leafIds.push(budgetLine.id);
      }
    }

    this.parentsMap = parentsMap;
    this.ancetryMap = ancetryMap;
    this.descendentsMap = descendentsMap;
    this.childrenMap = childrenMap;

    // set lineTotalsMap (must be after setting other maps)
    for(const leaf of leafIds) {
      this.bubbleLineTotalsUpward(leaf);
    }
  }

  private insertLineage(id: number, parentId: number): void{
    this.parentsMap?.set(id, parentId);

    if(parentId === null || parentId === undefined || parentId === 0){
      this.ancetryMap?.set(id, []);
    }
    else {
      this.ancetryMap?.set(id, [...this.getAncenstorIds(parentId), parentId]);
    }

    this.descendentsMap?.set(id, []);
    for(const ancestorId of this.getAncenstorIds(id)){
      this.descendentsMap?.get(ancestorId)?.push(id);
    }
    
    this.childrenMap?.set(id, []);
    this.childrenMap?.get(parentId)?.push(id);

    this.agConfig.updateLineTotals(id);
  }

  private removeLineage(id: number, parentId: number): void {
    let descendentIds = this.getDescendantIds(id);
    let ancestorIds = this.getAncenstorIds(id);

    // looking retrospectively
    this.parentsMap.delete(id);
    this.ancetryMap.delete(id);
    for(const descendentId of descendentIds){
      this.parentsMap.delete(descendentId);
      this.ancetryMap.delete(descendentId);
    }

    // Looking prospectively
    let ancestorsdescendants: number[];
    let ancestorsChildren: number[];
    let index: number;
    for(const ancestorId of ancestorIds){
      ancestorsdescendants = this.getDescendantIds(ancestorId);
      index = ancestorsdescendants.indexOf(id);
      if(index > -1) this.getDescendantIds(ancestorId)?.splice(index, 1);

      ancestorsChildren = this.getChildIds(ancestorId);
      index = ancestorsChildren.indexOf(id);
      if(index > -1) this.childrenMap.get(ancestorId)?.splice(index, 1);
    }

    let triggerId: number = this.hasDescendants(parentId) ? this.getChildIds(parentId)[0] : parentId;
    this.agConfig.updateLineTotals(triggerId);
  }

  public bubbleLineTotalsUpward(id: number): void {
    if(id === null || id === undefined || id === 0) return;
    
    let parentId = this.getParentId(id);
    let siblingIds = this.getChildIds(parentId);
    let parentLineTotal = siblingIds.reduce((sum, siblingId) => sum += this.getLineTotal(siblingId), 0);
    this.setLineTotal(parentId, parentLineTotal);

    this.bubbleLineTotalsUpward(parentId);
}

  public getParentId(id: number): number {
    return this.parentsMap?.get(id) ?? 0;
  }

  public getAncenstorIds(id: number): number[] {
    return this.ancetryMap?.get(id) ?? [];
  }

  public getDescendantIds(parentId: number): number[] {
    return this.descendentsMap?.get(parentId) ?? [];
  }

  public hasDescendants(parentId: number): boolean {
    return !!this.getDescendantIds(parentId)?.length;
  }

  public getChildIds(parentId: number): number[] {
    return this.childrenMap?.get(parentId) ?? [];
  }

  public setLineTotal(id: number, lineTotal: number): void {
    this.lineTotalMap?.set(id, lineTotal);
  }

  public getLineTotal(id: number): number {
    return this.lineTotalMap?.get(id) ?? 0;
  }

  public getBudgetTotal(): number {
    return this.getLineTotal(0);
  }

  public getNumLines(): number {
    return this.gridApi.getDisplayedRowCount();
  }

  public getBudgetLines(): BudgetLine[] {
    let budgetLines: BudgetLine[] = [];
    this.gridApi.forEachNode((node, index) => budgetLines.push({...node.data, lineNum: index} as BudgetLine));
    return budgetLines;
  }

  public newBudgetLine(parentId: number = 0): BudgetLine {
    return {
      id: this.nextCreatedLineId--,
      budgetId: this.budgetId,
      parentId: parentId ?? 0,
      title: "",
      rate: 1.0,
      quantity: 1.0,
      lineTotal: 1.0,
      notes: "",
      lineNum: 0
    } as BudgetLine;
  }

  public addBudgetLines(newBudgetLines: BudgetLine[], newIndex: number = -1): void {
    if(!newBudgetLines || !newBudgetLines.length) return;

    newBudgetLines.forEach(budgetLine => {
      this.insertLineage(budgetLine.id, budgetLine.parentId);
    });

    let applyTransactionParams = { add: newBudgetLines };
    if(newIndex !== -1) applyTransactionParams["addIndex"] = newIndex;
    this.gridApi.applyTransaction(applyTransactionParams);
  }

  public addSiblingBudgetLine(params: ICellRendererParams){
    let newLine = this.newBudgetLine(params.data.parentId);
    let numDescendants = this.getDescendantIds(params.data.id).length;
    let newIndex = params.node.rowIndex + numDescendants + 1;
    this.addBudgetLines([newLine], newIndex);
  }

  public addChildBudgetLine(params: ICellRendererParams){
    let newLine = this.newBudgetLine(params.data.id);
    let newIndex = params.node.rowIndex + 1;
    this.addBudgetLines([newLine], newIndex);
  }

  public deleteBudgetLine(params: ICellRendererParams){
    let idsToDelete = this.getDescendantIds(params.node.data.id);
    idsToDelete.push(params.node.data.id);
    let budgetLines: BudgetLine[] = [];
    this.gridApi.forEachNode((node: IRowNode, _: number) => {
      if(idsToDelete.indexOf(node.data.id) > -1){
        budgetLines.push(node.data as BudgetLine);
      }
    });
    this.removeLineage(params.node.data.id, params.node.data.parentId);
    this.gridApi.applyTransaction({remove: budgetLines});
  }

}
