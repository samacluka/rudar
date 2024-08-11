import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ToolbarComponent } from '../partials/toolbar/toolbar.component';
import { ConstantsListComponent } from "./constants-list/constants-list.component";
import { HttpService } from '../../services/http.service';
import { Subscription } from 'rxjs';
import { Constant, Expression, MathData, Parameter, StaticData, UOM, Location, Currency, DataType } from '../../models';
import { ParametersListComponent } from './parameters-list/parameters-list.component';
import { ExpressionsListComponent } from './expressions-list/expressions-list.component';

@Component({
  selector: 'app-math',
  standalone: true,
  imports: [CommonModule, ToolbarComponent, ConstantsListComponent, ParametersListComponent, ExpressionsListComponent],
  templateUrl: './math.component.html',
  styleUrl: './math.component.scss'
})
export class MathComponent {

  locations: Location[];
  currencies: Currency[];
  uoms: UOM[];

  functions: string[];
  dataTypes: DataType[];
  constants: Constant[];
  parameters: Parameter[];
  expressions: Expression[];

  uomMap: Map<number, string>;
  dataTypeMap: Map<number, string>;

  private httpGetStaticDataSubscription: Subscription;
  private httpGetMathDataSubscription: Subscription;

  constructor(private httpService: HttpService) {}

  ngOnInit(): void {
    this.httpGetStaticDataSubscription = this.httpService.getStaticData().subscribe((data: StaticData) => {
      this.locations = data?.locations;
      this.currencies = data?.currencies;
      this.uoms = data?.uoms;
      this.uomMap = new Map( this.uoms?.map(c => [c.id, c.abbreviation ?? '']) );
    });

    this.httpGetMathDataSubscription = this.httpService.getMathData().subscribe((data: MathData) => {
      this.functions = data?.functions;
      this.dataTypes = data?.dataTypes;
      this.constants = data?.constants;
      this.parameters = data?.parameters;
      this.expressions = data?.expressions;
      this.dataTypeMap = new Map( this.dataTypes?.map(c => [c.id, c.name ?? '']) );

      console.log("this.dataTypes", this.dataTypes);
    });
  }

  ngOnDestroy(): void {
    if(this.httpGetStaticDataSubscription) this.httpGetStaticDataSubscription.unsubscribe();
    if(this.httpGetMathDataSubscription) this.httpGetMathDataSubscription.unsubscribe();
  }

}
