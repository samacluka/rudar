import { ComponentFixture, TestBed } from '@angular/core/testing';

import { EditableListButtonsComponent } from './editable-list-buttons.component';

describe('BaseEditableListButtonsComponent', () => {
  let component: EditableListButtonsComponent;
  let fixture: ComponentFixture<EditableListButtonsComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [EditableListButtonsComponent]
    })
    .compileComponents();
    
    fixture = TestBed.createComponent(EditableListButtonsComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
