import { Injectable } from '@angular/core';
import { AuthService } from './auth.service';
import { Observable } from 'rxjs';
import { webSocket, WebSocketSubject } from 'rxjs/webSocket';
import { environment } from "../../environments/environment";

@Injectable({
  providedIn: 'root'
})
export class LogsWebSocketService {

  private socket$: WebSocketSubject<any>;

  constructor(private authService: AuthService) {}

  connect(): void {
    if(this.socket$) return;

    const secure: boolean = window.location.protocol === "https:";

    const jwtToken = this.authService.getToken();
    this.socket$ = webSocket({
      url: `ws${secure ? 's' : ''}://${environment.API_HOST}/ws/?token=${jwtToken}`,
      deserializer: msg => msg.data,
    });
  }

  getLogs(): Observable<string> {
    return this.socket$.asObservable();
  }

  sendMessage(message: string): void {
    if (this.socket$) {
      this.socket$.next(message);
    }
  }

  close(): void {
    if (this.socket$) {
      this.socket$.complete();
    }
  }
  
}
