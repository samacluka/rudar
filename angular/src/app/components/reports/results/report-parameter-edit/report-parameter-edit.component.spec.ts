import { ComponentFixture, TestBed } from '@angular/core/testing';

import { ReportParameterEditComponent } from './report-parameter-edit.component';

describe('ReportParameterEditComponent', () => {
  let component: ReportParameterEditComponent;
  let fixture: ComponentFixture<ReportParameterEditComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [ReportParameterEditComponent]
    })
    .compileComponents();
    
    fixture = TestBed.createComponent(ReportParameterEditComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
