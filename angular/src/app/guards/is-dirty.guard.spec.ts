import { TestBed } from '@angular/core/testing';
import { CanDeactivateFn } from '@angular/router';

import { isDirtyGuard } from './is-dirty.guard';

describe('isDirtyGuard', () => {
  const executeGuard: CanDeactivateFn = (...guardParameters) => 
      TestBed.runInInjectionContext(() => isDirtyGuard(...guardParameters));

  beforeEach(() => {
    TestBed.configureTestingModule({});
  });

  it('should be created', () => {
    expect(executeGuard).toBeTruthy();
  });
});
