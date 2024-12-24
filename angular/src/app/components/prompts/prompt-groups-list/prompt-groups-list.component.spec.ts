import { ComponentFixture, TestBed } from '@angular/core/testing';

import { PromptGroupsListComponent } from './prompt-groups-list.component';

describe('PromptGroupsListComponent', () => {
  let component: PromptGroupsListComponent;
  let fixture: ComponentFixture<PromptGroupsListComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [PromptGroupsListComponent]
    })
    .compileComponents();
    
    fixture = TestBed.createComponent(PromptGroupsListComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
