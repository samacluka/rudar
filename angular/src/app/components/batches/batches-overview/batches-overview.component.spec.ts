import { ComponentFixture, TestBed } from '@angular/core/testing';

import { BatchesOverviewComponent } from './batches-overview.component';

describe('BatchesOverviewComponent', () => {
  let component: BatchesOverviewComponent;
  let fixture: ComponentFixture<BatchesOverviewComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [BatchesOverviewComponent]
    })
    .compileComponents();
    
    fixture = TestBed.createComponent(BatchesOverviewComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
