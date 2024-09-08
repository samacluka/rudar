import { HttpClient } from '@angular/common/http';
import { Injectable } from '@angular/core';
import { ROLE, User } from '../models';
import { LsService } from './ls.service';
import { tap, shareReplay } from 'rxjs';
import { HttpService } from './http.service';

interface AuthResponse {
  user: User,
  jwt: string,
  expiry: Date
}

@Injectable({
  providedIn: 'root'
})
export class AuthService {

  public loginRoute: string = '/api/auth/login';
  private userKey: string = 'user';
  private jwtKey: string = 'access_token';

  constructor(private http: HttpClient, private lsService: LsService) {}

  login(username:string, password:string) {
    const url: string = HttpService.prepareURL(this.loginRoute);
    return this.http.post<AuthResponse>(url, {username, password})
        .pipe(
          tap(res => this.setSession(res)),
          shareReplay()
        );
  }
        
  private setSession(authResponse: AuthResponse) {
      this.lsService.setWithExpiryDate(this.userKey, authResponse.user, authResponse.expiry);
      this.lsService.setWithExpiryDate(this.jwtKey, authResponse.jwt, authResponse.expiry);
  }

  public getCurrentUser(): User {
    if(this.isLoggedOut()) return null;
    return this.lsService.get(this.userKey) as User;
  }

  public isAdmin(): boolean {
    let user: User = this.getCurrentUser();
    if(user == null) return false;
    return user.role.id === ROLE.ADMIN;
  }

  public getToken(): string {
    if(this.isLoggedOut()) return null;
    return this.lsService.get(this.jwtKey);
  }

  public logout(): void {
    this.lsService.remove(this.jwtKey);
  }

  public isLoggedIn(): boolean {
    return new Date() < this.getExpirationDate();
  }

  public isLoggedOut(): boolean {
      return !this.isLoggedIn();
  }

  public getExpirationDate(): Date {
    return this.lsService.getExpiry(this.jwtKey);
  }
  
}
