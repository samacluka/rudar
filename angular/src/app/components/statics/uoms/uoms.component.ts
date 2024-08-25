import { Component } from '@angular/core';
import { ToolbarComponent } from '../../partials/toolbar/toolbar.component';
import { DimensionsListComponent } from "../dimensions-list/dimensions-list.component";
import { BehaviorSubject, Observable } from 'rxjs';
import { Dimension } from '../../../models';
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
  private _dimensions = new BehaviorSubject<Dimension[]>([]);
  dimensions: Observable<Dimension[]> = this._dimensions.asObservable();

  onDimensionsChange(dimensions: Dimension[]){
    this._dimensions.next(dimensions);
    this.dimensionsLoaded = true;
  }

}
