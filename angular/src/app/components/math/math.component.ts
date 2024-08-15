import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import {MatExpansionModule} from '@angular/material/expansion';
import {MatListModule} from '@angular/material/list';
import { ToolbarComponent } from '../partials/toolbar/toolbar.component';
import { ConstantsListComponent } from "./constants-list/constants-list.component";
import { HttpService } from '../../services/http.service';
import { BehaviorSubject, Observable, Subscription } from 'rxjs';
import { Constant, Expression, MathData, Parameter, StaticData, UOM, Location, Currency, DataType, MathFunction, DATA_TYPE } from '../../models';
import { ParametersListComponent } from './parameters-list/parameters-list.component';
import { ExpressionsListComponent } from './expressions-list/expressions-list.component';

@Component({
  selector: 'app-math',
  standalone: true,
  imports: [CommonModule, ToolbarComponent, MatExpansionModule, MatListModule, ConstantsListComponent, ParametersListComponent, ExpressionsListComponent],
  templateUrl: './math.component.html',
  styleUrl: './math.component.scss'
})
export class MathComponent {

  locations: Location[];
  currencies: Currency[];
  uoms: UOM[];

  functions: MathFunction[];
  dataTypes: DataType[];
  constants: Constant[];
  parameters: Parameter[];
  expressions: Expression[];

  uomMap: Map<number, string>;
  dataTypeMap: Map<number, string>;

  constantsVariableNames: string[] = [];
  parametersVariableNames: string[] = [];
  expressionsVariableNames: string[] = [];

  private _duplicates = new BehaviorSubject<string[]>([]);
  duplicates: Observable<string[]> = this._duplicates.asObservable();

  private httpGetStaticDataSubscription: Subscription;
  private httpGetMathDataSubscription: Subscription;

  constructor(private httpService: HttpService) {}

  ngOnInit(): void {
    this.httpGetStaticDataSubscription = this.httpService.getStaticData().subscribe((data: StaticData) => {
      this.locations = data?.locations ?? [];
      this.currencies = data?.currencies ?? [];
      this.uoms = data?.uoms ?? [];
      this.uomMap = new Map( this.uoms?.map(c => [c.id, c.abbreviation ?? '']) );
    });

    this.httpGetMathDataSubscription = this.httpService.getMathData().subscribe((data: MathData) => {
      this.functions = data?.functions ?? [];
      this.dataTypes = data?.dataTypes ?? [];
      this.constants = data?.constants ?? [];
      this.parameters = data?.parameters ?? [];
      this.expressions = data?.expressions ?? [];
      this.dataTypeMap = new Map( this.dataTypes?.map(c => [c.id, c.name ?? '']) );
    });
  }

  getLink(func: MathFunction){
    const args: string = "double-".repeat(func.numArgs);
    return `https://docs.oracle.com/javase/8/docs/api/java/lang/Math.html#${func.name}-${args}`;
  }

  getDisp(func: MathFunction){
    if(func.numArgs === 0){
      return `x = <strong>${func.name}</strong>()`;
    }
    else if(func.numArgs === 1){
      return `y = <strong>${func.name}</strong>(x)`
    }
    else if(func.numArgs === 2){
      return `z = <strong>${func.name}</strong>(x, y)`
    }
    else if(func.numArgs === 3){
      return `a = <strong>${func.name}</strong>(x, y, z)`
    }
    else {
      return func.name;
    }
  }

  onConstantsChange(constants: Constant[]){
    this.constants = constants;
    this.constantsVariableNames = constants?.map(c => c.variableName);
    this.checkDuplicates();
  }

  onParametersChange(parameters: Parameter[]){
    this.parameters = parameters;
    this.parametersVariableNames = parameters?.filter(p => p.dataTypeId === DATA_TYPE.NUMBER).map(p => p.variableName);
    this.checkDuplicates();
  }

  onExpressionsChange(expressions: Expression[]){
    this.expressions = expressions;
    this.expressionsVariableNames = expressions?.map(e => e.variableName);
    this.checkDuplicates();
  }

  checkDuplicates(){    
    const allVariableNames = [
      ...(this.constantsVariableNames ?? []),
      ...(this.parametersVariableNames ?? []),
      ...(this.expressionsVariableNames ?? [])
    ];
    const uniqueVariableNames = new Set(allVariableNames);

    this._duplicates.next([...allVariableNames.filter(variableName => {
      if(uniqueVariableNames.has(variableName)){
        uniqueVariableNames.delete(variableName);
        return false;
      }
      return true;
    })]);
  }

  ngOnDestroy(): void {
    if(this.httpGetStaticDataSubscription) this.httpGetStaticDataSubscription.unsubscribe();
    if(this.httpGetMathDataSubscription) this.httpGetMathDataSubscription.unsubscribe();
  }

}
