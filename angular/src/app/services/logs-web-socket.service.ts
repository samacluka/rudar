import { Injectable } from '@angular/core';
import { AuthService } from './auth.service';
import { Observable, Subscription } from 'rxjs';
import { webSocket, WebSocketSubject } from 'rxjs/webSocket';
import { environment } from "../../environments/environment";

@Injectable({
  providedIn: 'root'
})
export class LogsWebSocketService {

  private socket$: WebSocketSubject<any>;
  private socketSubscription: Subscription;

  constructor(private authService: AuthService) {}

  connect(): boolean {
    if(this.socket$) return false;

    const secure: boolean = window.location.protocol === "https:";

    const jwtToken = this.authService.getToken();
    this.socket$ = webSocket({
      url: `${secure ? 'wss' : 'ws'}://${environment.API_HOST}/ws?token=${jwtToken}`,
      deserializer: msg => msg.data,
    });

    // subscribe to activate WS
    this.socketSubscription = this.socket$.subscribe({
      next: (msg) => { /* DNGN */ },
      error: (err) => { /* DNGN */ },
      complete: () => { /* DNGN */ }
    });

    return true;
  }

  getLogs(): Observable<string> {
    return this.socket$.asObservable();
  }

  sendMessage(message: string): void {
    if (this.socket$) this.socket$.next(message);
  }

  close(): void {
    if (this.socket$) {
      this.socket$.complete();
      this.socket$ = null;
    }

    if (this.socketSubscription) {
      this.socketSubscription.unsubscribe();
    }
  }
  
}
