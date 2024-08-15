import { ComponentFixture, TestBed } from '@angular/core/testing';

import { TestExpressionsDialogComponent } from './test-expressions-dialog.component';

describe('TestExpressionsDialogComponent', () => {
  let component: TestExpressionsDialogComponent;
  let fixture: ComponentFixture<TestExpressionsDialogComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [TestExpressionsDialogComponent]
    })
    .compileComponents();
    
    fixture = TestBed.createComponent(TestExpressionsDialogComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
