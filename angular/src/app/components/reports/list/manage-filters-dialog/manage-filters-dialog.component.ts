import { CommonModule } from '@angular/common';
import { Component, Inject, OnInit } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MAT_DIALOG_DATA, MatDialogModule, MatDialogRef } from '@angular/material/dialog';
import { MatIconModule } from '@angular/material/icon';
import { FormsModule } from '@angular/forms';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatInputModule } from '@angular/material/input';
import { Subscription } from 'rxjs';
import { HttpService } from '../../../../services/http.service';
import { Filter, ListQuery, AgSortModel } from '../../../../models';
import { MatListModule } from '@angular/material/list';
import { FilterModel } from 'ag-grid-community';
import { isValidFilter, generateDescription } from './filter-description.util';

@Component({
  selector: 'app-manage-filters-dialog',
  standalone: true,
  imports: [CommonModule, MatDialogModule, MatButtonModule, MatIconModule, MatListModule, FormsModule, MatFormFieldModule, MatInputModule],
  templateUrl: './manage-filters-dialog.component.html',
  styleUrls: ['./manage-filters-dialog.component.scss']
})
export class ManageFiltersDialogComponent implements OnInit {

  public name: string;
  public filters: Filter[];
  public parameters: Map<number, string>; 
  public expressions: Map<number, string>; 

  private httpGetFiltersSubscription: Subscription;
  private httpSaveFilterSubscription: Subscription;
  private httpToggleFavouriteSubscription: Subscription;
  private httpDetletFiltersSubscription: Subscription;

  constructor(private httpService: HttpService, public dialogRef: MatDialogRef<ManageFiltersDialogComponent>, @Inject(MAT_DIALOG_DATA) public data: any) { }

  ngOnInit(): void {
    this.httpGetFiltersSubscription = this.httpService.getFilterList().subscribe((filters: Filter[]) => {
      this.filters = filters;
    });

    this.parameters = new Map( this.data.parameters?.map(p => [p.id, p.displayName]) );
    this.expressions = new Map( this.data.expressions?.map(e => [e.id, e.displayName]) );
  }

  generateDescription(filterModel: FilterModel, sortModels: AgSortModel[]): string {
    return generateDescription(filterModel, sortModels, this.parameters, this.expressions);
  }

  isValidFilter(filterModel: FilterModel, sortModels: AgSortModel[]): boolean {
    return isValidFilter(filterModel, sortModels, this.parameters, this.expressions);
  }

  applyFilter(filter: Filter): void {
    this.data.that.filterModels = filter.request.filterModels;
    this.data.that.sortModels = filter.request.sortModels;

    if(filter.request.filterModels){
      this.data.that.gridApi.setFilterModel(filter.request.filterModels);
    }

    if(filter.request.sortModels){
      this.data.that.gridApi.applyColumnState({
        state: filter.request.sortModels,
        defaultState: { sort: null },
      });
    }

    this.data.that.getReports();
    this.dialogRef.close();
  }

  save(unsaved: ListQuery): void {
    let filter = {
      id: null,
      name: this.name,
      request: unsaved,
      hash: null,
      favourite: false,
    } as Filter;

    this.httpSaveFilterSubscription = this.httpService.saveFilters([filter]).subscribe((newFilters) => {
      if(newFilters[0]){
        this.filters.unshift(newFilters[0]);
        this.name = '';
      }
    });
  }

  toggleFavourtite(filter: Filter, index: number): void {
    this.httpToggleFavouriteSubscription = this.httpService.toggleFavourite([filter]).subscribe(() => {
      filter.favourite = !filter.favourite;
    });
  }

  deleteFilters(filter: Filter, index: number): void {
    this.httpDetletFiltersSubscription = this.httpService.deleteFilters([filter]).subscribe(() => {
      this.filters.splice(index, 1);
    });
  }

  ngOnDestroy(): void {
    if(this.httpGetFiltersSubscription) this.httpGetFiltersSubscription.unsubscribe();
    if(this.httpSaveFilterSubscription) this.httpSaveFilterSubscription.unsubscribe();
    if(this.httpToggleFavouriteSubscription) this.httpToggleFavouriteSubscription.unsubscribe();
    if(this.httpDetletFiltersSubscription) this.httpDetletFiltersSubscription.unsubscribe();
  }

}
