import { ComponentFixture, TestBed } from '@angular/core/testing';

import { ManageFiltersDialogComponent } from './manage-filters-dialog.component';

describe('ManageFiltersDialogComponent', () => {
  let component: ManageFiltersDialogComponent;
  let fixture: ComponentFixture<ManageFiltersDialogComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [ManageFiltersDialogComponent]
    })
    .compileComponents();
    
    fixture = TestBed.createComponent(ManageFiltersDialogComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
