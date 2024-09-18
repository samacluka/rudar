import { Component } from '@angular/core';
import { ToolbarComponent } from '../../partials/toolbar/toolbar.component';
import { DimensionsListComponent } from "./dimensions-list/dimensions-list.component";
import { UomListComponent } from './uom-list/uom-list.component';
import { BehaviorSubject, Observable } from 'rxjs';
import { Dimension } from '../../../models';
import { CanComponentDeactivate } from '../../../guards/is-dirty.guard';

@Component({
  selector: 'app-units',
  standalone: true,
  imports: [ToolbarComponent, DimensionsListComponent, UomListComponent],
  templateUrl: './units.component.html',
  styleUrl: './units.component.scss'
})
export class UnitsComponent implements CanComponentDeactivate {

  dimensionsLoaded: boolean = false;
  private _dimensions = new BehaviorSubject<Dimension[]>([]);
  dimensions: Observable<Dimension[]> = this._dimensions.asObservable();

  onDimensionsChange(dimensions: Dimension[]){
    this._dimensions.next(dimensions);
    this.dimensionsLoaded = true;
  }

  dimensionsListDirty: boolean = false;
  uomListDirty: boolean = false;
  canDeactivate(): boolean {
    return !this.uomListDirty && !this.dimensionsListDirty;
  }
}
