import { Injectable } from '@angular/core';
import { StaticService } from './static.service';

@Injectable({
  providedIn: 'root'
})
export class LsService {

  private defaultExpiryMilliseconds: number = 10 * 60 * 60 * 1000; // 10 hrs
  private expirySuffix: string = "-expiry";

  constructor() { }

  public flushExpired() {
    Object.keys(localStorage).forEach(key => {
      if (!key.endsWith(this.expirySuffix)) {
        this.clearIfExpired(key);
      }
    });
  }

  public purge() {
    localStorage.clear();
  }

  public get(key: any): any {
    if(!key) return;
    key = this.getKey(key);
    this.clearIfExpired(key);
    return JSON.parse(localStorage.getItem(key));
  }

  public set(key: any, value: any, expiryMilliSeconds: number = this.defaultExpiryMilliseconds): void {
    if(!key) return;
    key = this.getKey(key);
    localStorage.setItem(key, JSON.stringify(value));

    if(expiryMilliSeconds){
      const now = new Date();
      localStorage.setItem(this.getExpiryKey(key), JSON.stringify(new Date(now.getTime() + expiryMilliSeconds)))
    }
  }

  public remove(key: any): void {
    if(!key) return;
    key = this.getKey(key);
    localStorage.removeItem(key);
    localStorage.removeItem(this.getExpiryKey(key));
  }

  public exists(key: any): boolean {
    key = this.getKey(key);
    this.clearIfExpired(key);
    return localStorage.getItem(key) !== null;
  }

  public getExpiryDate(key: any): Date {
    if(!key || localStorage.getItem(key) === null) return null;
    const expiryKey: string = this.getExpiryKey(key);
    const expiryDateString: string = JSON.parse(localStorage.getItem(expiryKey));
    if(!expiryDateString) return null;
    return new Date(expiryDateString);
  }

  public isExpired(key: any): boolean {
    const expiryDate = this.getExpiryDate(key);
    if(expiryDate == null || expiryDate.getTime() > Date.now()){
      return false;
    }
    return true;
  }

  public clearIfExpired(key: any): void {
    if (this.isExpired(key)) {
      this.remove(key);
    }
  }

  private getExpiryKey(key: any): string {
    if(key.endsWith(this.expirySuffix)) return key;
    return `${this.getKey(key)}${this.expirySuffix}`;
  }

  private getKey(key: any): string {
    switch(typeof key){
      case 'string': return key;
      case 'object': return `${StaticService.unsecureHash(key)}`;
      case 'number': return `${key}`;
      default: return key;
    }
  }

}
