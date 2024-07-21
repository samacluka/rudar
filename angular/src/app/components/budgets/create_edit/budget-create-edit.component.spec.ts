import { ComponentFixture, TestBed } from '@angular/core/testing';

import { BudgetCreateEditComponent } from './budget-create-edit.component';

describe('BudgetCreateEditComponent', () => {
  let component: BudgetCreateEditComponent;
  let fixture: ComponentFixture<BudgetCreateEditComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [BudgetCreateEditComponent]
    })
    .compileComponents();
    
    fixture = TestBed.createComponent(BudgetCreateEditComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
