import { Injectable } from '@angular/core';
import { StaticService } from './static.service';

@Injectable({
  providedIn: 'root'
})
export class LsService {

  private defaultExpiryMinutes: number = 12 * 60; // 12 hrs
  private expirySuffix: string = "-expiry";

  constructor() { }

  public flushExpired() {
    Object.keys(localStorage).forEach(key => {
        if (key.endsWith(this.expirySuffix)) {
            const expiryDateString = localStorage.getItem(key);
            if (expiryDateString) {
                const expiryDate = new Date(expiryDateString);
                if (expiryDate.getTime() < Date.now()) {
                    localStorage.removeItem(key);
                    
                    const associatedKey = key.replace(this.expirySuffix, "");
                    localStorage.removeItem(associatedKey);
                }
            }
        }
    });
  }

  public get(key: any): any {
    if(!key) return;
    key = this.prepareKey(key);
    this.flushExpired();
    return JSON.parse(localStorage.getItem(key));
  }

  public set(key: any, value: any, expiry: number = this.defaultExpiryMinutes): void {
    if(expiry){
      const now = new Date();
      this.setWithExpiryDate(key, value, new Date(now.getTime() + expiry * 60000))
    }
    else {
      this.setWithExpiryDate(key, value);
    }
  }

  public setWithExpiryDate(key: any, value: any, expiry: Date = null): void {
    if(!key) return;
    key = this.prepareKey(key);
    localStorage.setItem(key, JSON.stringify(value));
    if(expiry){
      localStorage.setItem(`${key}${this.expirySuffix}`, JSON.stringify(expiry));
    }
  }

  public remove(key: any): void {
    if(!key) return;
    key = this.prepareKey(key);
    localStorage.removeItem(key);
    localStorage.removeItem(`${key}${this.expirySuffix}`);
  }

  public exists(key: any): boolean {
    return this.get(key) !== null;
  }

  public getExpiry(key: any): Date {
    if(!key || !this.exists(key)) return null;
    key = this.prepareKey(key);
    return new Date(this.get(`${key}${this.expirySuffix}`));
  }

  private prepareKey(key: any): string {
    switch(typeof key){
      case 'object': return `${StaticService.unsecureHash(key)}`;
      case 'number': return `${key}`;
      default: return key;
    }
  }

}
