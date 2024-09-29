import { ComponentFixture, TestBed } from '@angular/core/testing';

import { RunBatchDialogComponent } from './run-batch-dialog.component';

describe('PromptSelectDialogComponent', () => {
  let component: RunBatchDialogComponent;
  let fixture: ComponentFixture<RunBatchDialogComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [RunBatchDialogComponent]
    })
    .compileComponents();
    
    fixture = TestBed.createComponent(RunBatchDialogComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
