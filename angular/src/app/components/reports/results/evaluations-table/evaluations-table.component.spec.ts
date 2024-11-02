import { ComponentFixture, TestBed } from '@angular/core/testing';

import { EvaluationsTableComponent } from './evaluations-table.component';

describe('EvaluationsTableComponent', () => {
  let component: EvaluationsTableComponent;
  let fixture: ComponentFixture<EvaluationsTableComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [EvaluationsTableComponent]
    })
    .compileComponents();
    
    fixture = TestBed.createComponent(EvaluationsTableComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
