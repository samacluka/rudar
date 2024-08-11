import { ComponentFixture, TestBed } from '@angular/core/testing';

import { ExpressionsListComponent } from './expressions-list.component';

describe('ExpressionsListComponent', () => {
  let component: ExpressionsListComponent;
  let fixture: ComponentFixture<ExpressionsListComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [ExpressionsListComponent]
    })
    .compileComponents();
    
    fixture = TestBed.createComponent(ExpressionsListComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
