import { Component, ViewChild } from '@angular/core';
import { ToolbarComponent } from '../partials/toolbar/toolbar.component';
import { DimensionsListComponent } from "./dimensions-list/dimensions-list.component";
import { UomListComponent } from './uom-list/uom-list.component';
import { BehaviorSubject, Observable } from 'rxjs';
import { Dimension } from '../../models';
import { CanComponentDeactivate } from '../../guards/is-dirty.guard';

@Component({
  selector: 'app-units',
  standalone: true,
  imports: [ToolbarComponent, DimensionsListComponent, UomListComponent],
  templateUrl: './units.component.html',
  styleUrl: './units.component.scss'
})
export class UnitsComponent implements CanComponentDeactivate {

  @ViewChild(DimensionsListComponent) dimensionsListComponent!: DimensionsListComponent;
  @ViewChild(UomListComponent) uomListComponent!: UomListComponent;

  dimensionsLoaded: boolean = false;
  private _dimensions = new BehaviorSubject<Dimension[]>([]);
  dimensions: Observable<Dimension[]> = this._dimensions.asObservable();

  onDimensionsChange(dimensions: Dimension[]){
    this._dimensions.next(dimensions);
    this.dimensionsLoaded = true;
  }

  canDeactivate(): boolean {
    return this.dimensionsListComponent.canDeactivate() && this.uomListComponent.canDeactivate();
  }
}
