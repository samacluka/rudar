import { Component, ViewChild } from '@angular/core';
import { ToolbarComponent } from '../partials/toolbar/toolbar.component';
import { DimensionsListComponent } from "./dimensions-list/dimensions-list.component";
import { UomListComponent } from './uom-list/uom-list.component';
import { BehaviorSubject, Observable } from 'rxjs';
import { Dimension, UOM } from '../../models';
import { CanComponentDeactivate } from '../../guards/is-dirty.guard';
import { ConversionsListComponent } from "./conversions-list/conversions-list.component";
import { PythonFunctionsExpansionPanelComponent } from "../partials/python-functions-expansion-panel/python-functions-expansion-panel.component";

@Component({
  selector: 'app-units',
  standalone: true,
  imports: [ToolbarComponent, DimensionsListComponent, UomListComponent, ConversionsListComponent, PythonFunctionsExpansionPanelComponent],
  templateUrl: './units.component.html',
  styleUrl: './units.component.scss'
})
export class UnitsComponent implements CanComponentDeactivate {

  @ViewChild(DimensionsListComponent) dimensionsListComponent!: DimensionsListComponent;
  @ViewChild(UomListComponent) uomListComponent!: UomListComponent;
  @ViewChild(ConversionsListComponent) conversionsListComponent!: ConversionsListComponent;

  dimensionsLoaded: boolean = false;
  private _dimensions = new BehaviorSubject<Dimension[]>([]);
  dimensions: Observable<Dimension[]> = this._dimensions.asObservable();

  onDimensionsChange(dimensions: Dimension[]){
    this._dimensions.next(dimensions);
    setTimeout(() => this.dimensionsLoaded = true);
  }

  uomsLoaded: boolean = false;
  private _uoms = new BehaviorSubject<UOM[]>([]);
  uoms: Observable<UOM[]> = this._uoms.asObservable();

  onUomsChange(uoms: UOM[]){
    this._uoms.next(uoms);
    setTimeout(() => this.uomsLoaded = true);
  }

  canDeactivate(): boolean {
    return this.dimensionsListComponent.canDeactivate() 
            && this.uomListComponent.canDeactivate()
            && this.conversionsListComponent.canDeactivate();
  }
}
