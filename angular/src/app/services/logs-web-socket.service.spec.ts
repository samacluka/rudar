import { TestBed } from '@angular/core/testing';

import { LogsWebSocketService } from './logs-web-socket.service';

describe('LogsWebSocketService', () => {
  let service: LogsWebSocketService;

  beforeEach(() => {
    TestBed.configureTestingModule({});
    service = TestBed.inject(LogsWebSocketService);
  });

  it('should be created', () => {
    expect(service).toBeTruthy();
  });
});
