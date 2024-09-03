import { ComponentFixture, TestBed } from '@angular/core/testing';

import { PromptSelectDialogComponent } from './prompt-select-dialog.component';

describe('PromptSelectDialogComponent', () => {
  let component: PromptSelectDialogComponent;
  let fixture: ComponentFixture<PromptSelectDialogComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [PromptSelectDialogComponent]
    })
    .compileComponents();
    
    fixture = TestBed.createComponent(PromptSelectDialogComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
