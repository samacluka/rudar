import { Component, ViewChild } from '@angular/core';
import { CommonModule } from '@angular/common';
import {MatExpansionModule} from '@angular/material/expansion';
import {MatListModule} from '@angular/material/list';
import { ToolbarComponent } from '../partials/toolbar/toolbar.component';
import { ConstantsListComponent } from "./constants-list/constants-list.component";
import { HttpService } from '../../services/http.service';
import { BehaviorSubject, Observable, Subscription } from 'rxjs';
import { Constant, Expression, MathData, Parameter, UOM, DataType } from '../../models';
import { ParametersListComponent } from './parameters-list/parameters-list.component';
import { ExpressionsListComponent } from './expressions-list/expressions-list.component';
import { functions, MathFunction } from './math-functions.util';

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
  dataTypes: DataType[];
  constants: Constant[];
  parameters: Parameter[];
  expressions: Expression[];

  uoms: UOM[];
  uomMap: Map<number, string>;
  dataTypeMap: Map<number, string>;

  uomMapBuilt: boolean = false;
  dataTypeMapBuilt: boolean = false;

  constantsVariableNames: string[] = [];
  parametersVariableNames: string[] = [];
  expressionsVariableNames: string[] = [];

  private _duplicates = new BehaviorSubject<string[]>([]);
  duplicates: Observable<string[]> = this._duplicates.asObservable();

  private _availableVariableNames = new BehaviorSubject<string[]>([]);
  availableVariableNames: Observable<string[]> = this._availableVariableNames.asObservable();

  private httpGetUOMsDataSubscription: Subscription;
  private httpGetMathDataSubscription: Subscription;

  constructor(private httpService: HttpService) {
    this.totalFunctionCount = this.getTotalFunctionCount();
  }

  ngOnInit(): void {
    this.httpGetUOMsDataSubscription = this.httpService.getUOMs().subscribe((uoms: UOM[]) => {
      this.uoms = uoms ?? [];
      this.uomMap = new Map( this.uoms?.map(c => [c.id, c.name ?? '']) );
      setTimeout(() => this.uomMapBuilt = true);
    });

    this.httpGetMathDataSubscription = this.httpService.getMathData().subscribe((data: MathData) => {
      this.dataTypes = data?.dataTypes ?? [];
      this.constants = data?.constants ?? [];
      this.parameters = data?.parameters ?? [];
      this.expressions = data?.expressions ?? [];
      
      this.dataTypeMap = new Map( this.dataTypes?.map(c => [c.id, c.name ?? '']) );
      this.constantsVariableNames = this.constants.map(c => c.variableName);
      this.parametersVariableNames = this.parameters.map(p => p.variableName);
      this.expressionsVariableNames = this.expressions.map(e => e.variableName);

      setTimeout(() => {
        this.dataTypeMapBuilt = true;
        this.processVariableNames();
      });
      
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
    if(this.httpGetUOMsDataSubscription) this.httpGetUOMsDataSubscription.unsubscribe();
    if(this.httpGetMathDataSubscription) this.httpGetMathDataSubscription.unsubscribe();
  }

}
