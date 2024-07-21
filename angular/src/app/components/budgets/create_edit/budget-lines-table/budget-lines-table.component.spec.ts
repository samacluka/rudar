import { ComponentFixture, TestBed } from '@angular/core/testing';

import { BudgetLinesTableComponent } from './budget-lines-table.component';

describe('BudgetLinesTableComponent', () => {
  let component: BudgetLinesTableComponent;
  let fixture: ComponentFixture<BudgetLinesTableComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [BudgetLinesTableComponent]
    }).compileComponents();
    
    fixture = TestBed.createComponent(BudgetLinesTableComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
