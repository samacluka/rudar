import { Injectable } from '@angular/core';
import { AuthService } from './auth.service';
import { webSocket, WebSocketSubject } from 'rxjs/webSocket';
import { environment } from "../../environments/environment";

@Injectable({
  providedIn: 'root'
})
export class LogsWebSocketService {

  constructor(private authService: AuthService) {}

  public connect(batchId: number): WebSocketSubject<any> {
    const secure: boolean = window.location.protocol === "https:";
    const jwtToken = this.authService.getToken();
    return webSocket({
      url: `${secure ? 'wss' : 'ws'}://${environment.API_HOST}/ws?token=${jwtToken}&batchId=${batchId}`,
      deserializer: msg => msg.data,
    });
  }
}
