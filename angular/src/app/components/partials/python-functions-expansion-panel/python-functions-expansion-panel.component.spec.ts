import { ComponentFixture, TestBed } from '@angular/core/testing';

import { PythonFunctionsExpansionPanelComponent } from './python-functions-expansion-panel.component';

describe('PythonFunctionsExpansionPanelComponent', () => {
  let component: PythonFunctionsExpansionPanelComponent;
  let fixture: ComponentFixture<PythonFunctionsExpansionPanelComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [PythonFunctionsExpansionPanelComponent]
    })
    .compileComponents();
    
    fixture = TestBed.createComponent(PythonFunctionsExpansionPanelComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
