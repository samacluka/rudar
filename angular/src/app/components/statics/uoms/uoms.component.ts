import { Component } from '@angular/core';
import { ToolbarComponent } from '../../partials/toolbar/toolbar.component';
import { DimensionsListComponent } from "../dimensions-list/dimensions-list.component";
import { BehaviorSubject, Observable } from 'rxjs';
import { UOMDimension } from '../../../models';
import { UomListComponent } from '../uom-list/uom-list.component';

@Component({
  selector: 'app-uoms',
  standalone: true,
  imports: [ToolbarComponent, DimensionsListComponent, UomListComponent],
  templateUrl: './uoms.component.html',
  styleUrl: './uoms.component.scss'
})
export class UomsComponent {

  dimensionsLoaded: boolean = false;
  private _dimensions = new BehaviorSubject<UOMDimension[]>([]);
  dimensions: Observable<UOMDimension[]> = this._dimensions.asObservable();

  onUomDimensionsChange(uomDimensions: UOMDimension[]){
    this._dimensions.next(uomDimensions);
    this.dimensionsLoaded = true;
  }

}
