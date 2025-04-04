import { Component, ViewChild } from '@angular/core';
import { CommonModule } from '@angular/common';
import { MatExpansionModule } from '@angular/material/expansion';
import { MatListModule } from '@angular/material/list';
import { ToolbarComponent } from '../partials/toolbar/toolbar.component';
import { ConstantsListComponent } from "./constants-list/constants-list.component";
import { HttpService } from '../../services/http.service';
import { BehaviorSubject, combineLatest, map, Observable, Subscription } from 'rxjs';
import { UOM } from '../../models';
import { ParametersListComponent } from './parameters-list/parameters-list.component';
import { ExpressionsListComponent } from './expressions-list/expressions-list.component';
import { functions, MathFunction } from '../../utils/math.util';
import { UOMPlusMap } from './base-math.component';

@Component({
  selector: 'app-math',
  standalone: true,
  imports: [CommonModule, ToolbarComponent, MatExpansionModule, MatListModule, ConstantsListComponent, ParametersListComponent, ExpressionsListComponent],
  templateUrl: './math.component.html',
  styleUrl: './math.component.scss'
})
export class MathComponent {

  @ViewChild(ConstantsListComponent) constantsListComponent!: ConstantsListComponent;
  @ViewChild(ParametersListComponent) parametersListComponent!: ParametersListComponent;
  @ViewChild(ExpressionsListComponent) expressionsListComponent!: ExpressionsListComponent;

  functions: Map<string, MathFunction[]> = functions;

  constantsVariableNames: string[] = [];
  parametersVariableNames: string[] = [];
  expressionsVariableNames: string[] = [];

  private _duplicates = new BehaviorSubject<string[]>([]);
  duplicates: Observable<string[]> = this._duplicates.asObservable();

  private _availableVariableNames = new BehaviorSubject<string[]>([]);
  availableVariableNames: Observable<string[]> = this._availableVariableNames.asObservable();

  uoms: Observable<UOMPlusMap>;

  private variableNamesSubscription: Subscription;
  private httpGetMathDataSubscription: Subscription;

  constructor(private httpService: HttpService) {
    this.totalFunctionCount = this.getTotalFunctionCount();
  }

  ngOnInit(): void {
    this.uoms = this.httpService.getUOMs().pipe(map((uoms: UOM[]) => {
      return {
        uoms,
        uomMap: new Map( uoms?.map(c => [c.id, c.name ?? '']) )
      };
    }));
  }

  ngAfterViewInit() {
    this.variableNamesSubscription = combineLatest([
      this.constantsListComponent.variableNameChange,
      this.parametersListComponent.variableNameChange,
      this.expressionsListComponent.variableNameChange
    ]).subscribe(([constants, parameters, expressions]) => {
      this.constantsVariableNames = constants;
      this.parametersVariableNames = parameters;
      this.expressionsVariableNames = expressions;
      this.processVariableNames();
    });
  }

  getLink(func: MathFunction){
    const id: string = func.name.replace(/\(.*\)/, '');
    return `https://docs.python.org/3/library/math.html#math.${id}`;
  }

  totalFunctionCount: number;
  getTotalFunctionCount(): number {
    let sum: number = 0;
    for(let functions of this.functions.values()){
      sum += functions.length;
    }
    return sum;
  }  

  processVariableNames(){
    const allVariableNames = [
      ...(this.constantsVariableNames ?? []),
      ...(this.parametersVariableNames ?? []),
      ...(this.expressionsVariableNames ?? [])
    ];

    const uniqueVariableNames = new Set(allVariableNames);

    const duplicateVariableNames = [...allVariableNames.filter(variableName => {
      if(uniqueVariableNames.has(variableName)){
        uniqueVariableNames.delete(variableName);
        return false;
      }
      return true;
    })];

    this._duplicates.next(duplicateVariableNames);

    // Variables available to Expressions
    this._availableVariableNames.next([
      ...(this.constantsVariableNames ?? []),
      ...(this.parametersVariableNames ?? [])
    ]);
  }

  canDeactivate(): boolean {
    return this.constantsListComponent.canDeactivate()
          && this.parametersListComponent.canDeactivate()
          && this.expressionsListComponent.canDeactivate();
  }

  ngOnDestroy(): void {
    if(this.variableNamesSubscription) this.variableNamesSubscription.unsubscribe();
    if(this.httpGetMathDataSubscription) this.httpGetMathDataSubscription.unsubscribe();
  }

}
