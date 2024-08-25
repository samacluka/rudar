import { Injectable } from '@angular/core';
import { BehaviorSubject } from 'rxjs';
import { Currency, Location, UOM } from '../models';

interface Cache {
  flushExpired: () => void;
  get: (key: string) => any;
  set: (key: string, value: any, expiry: number) => void;
  remove: (key: string) => void;
}

@Injectable({
  providedIn: 'root'
})
export class StaticService {

  constructor() { }

  /* *** *************** *** */
  /* *** *** LSCACHE *** *** */
  /* *** *************** *** */

  private static lscache: Cache = {
    flushExpired: () => {
      Object.keys(localStorage).forEach(key => {
          if (key.endsWith("-expiry")) {
              const expiryDateString = localStorage.getItem(key);
              if (expiryDateString) {
                  const expiryDate = new Date(expiryDateString);
                  if (expiryDate.getTime() < Date.now()) {
                      localStorage.removeItem(key);
                      
                      const associatedKey = key.replace("-expiry", "");
                      localStorage.removeItem(associatedKey);
                  }
              }
          }
      });
    },

    get: (key: string) => {
      return JSON.parse(localStorage.getItem(key));
    },

    set: (key: string, value: any, expiry: number = null) => {
      localStorage.setItem(key, JSON.stringify(value));
      if(expiry){
        const now = new Date();
        const futureDate = new Date(now.getTime() + expiry * 60000);
        localStorage.setItem(`${key}-expiry`, JSON.stringify(futureDate));
      }
    },

    remove: (key: string) => {
      localStorage.removeItem(key);
      localStorage.removeItem(`${key}-expiry`);
    }

  };

  /* *** **************** *** */
  /* *** LSCACHE WRAPPERS *** */
  /* *** **************** *** */

  private static defaultExpiryMinutes: number = 12 * 60; // 12 hrs

  private static prepareLsCacheKey(key:any){
    StaticService.lscache.flushExpired();

    switch(typeof key){
      case 'object': return StaticService.unsecureHash(key);
      case 'number': return `${key}`;
      default: return key;
    }
  }

  private static lsKeyExists(key:any){
    return (null !== StaticService.lscache.get(key));
  }

  /* *** ********************** *** */
  /* *** SYNC + GET/SET HELPERS *** */
  /* *** ********************** *** */

  // set the values in both storage mechanisms
  private static lsSetAndSync(key:string, value:any, behaviourSubject:BehaviorSubject<any> = null){
    if(behaviourSubject != null) behaviourSubject.next(value);
    key = StaticService.prepareLsCacheKey(key);
    return StaticService.lscache.set(key, value, this.defaultExpiryMinutes);
  }

  // retrieve the value from localStorage and sync it with the observables
  // this method ensures we're making the best use of the lscache's expiry system
  private static lsGetAndSync(key:string, behaviourSubject:BehaviorSubject<any> = null){
    let retVal:any = null; // if not in localStorage we return an empty array

    key = StaticService.prepareLsCacheKey(key);
    if(StaticService.lsKeyExists(key)){
      retVal = StaticService.lscache.get(key);
    }

    // if(behaviourSubject != null) behaviourSubject.next(retVal); // we want the observable's value to be derived from the localStorage value

    return retVal;
  }

  private static lsUnsetAndSync(key:string, behaviourSubject:BehaviorSubject<any> = null){
    key = StaticService.prepareLsCacheKey(key);
    if(StaticService.lsKeyExists(key)){
      StaticService.lscache.remove(key);
    }

    if(behaviourSubject != null) behaviourSubject.next(null);
  }

  /* *** ***************** *** */
  /* *** GLOBALS VARIABLES *** */
  /* *** ***************** *** */

  // Locations
  private _locations = new BehaviorSubject<Array<Location>>([]);
  public locations = this._locations.asObservable(); // observable (subscribable) object exposed externally
  public setLocations(locations:Array<Location>){ StaticService.lsSetAndSync('locations', locations, this._locations); }
  public getLocations(){ return StaticService.lsGetAndSync('locations', this._locations); }
  public unsetLocations(){ return StaticService.lsUnsetAndSync('locations', this._locations); }

  // Currencies
  private _currencies = new BehaviorSubject<Array<Currency>>([]);
  public currencies = this._currencies.asObservable(); // observable (subscribable) object exposed externally
  public setCurrencies(currencies:Array<Currency>){ StaticService.lsSetAndSync('currencies', currencies, this._currencies); }
  public getCurrencies(){ return StaticService.lsGetAndSync('currencies', this._currencies); }
  public unsetCurrencies(){ return StaticService.lsUnsetAndSync('currencies', this._currencies); }

  // UOM
  private _UOM = new BehaviorSubject<Array<UOM>>([]);
  public UOM = this._UOM.asObservable(); // observable (subscribable) object exposed externally
  public setUOM(UOM:Array<UOM>){ StaticService.lsSetAndSync('UOM', UOM, this._UOM); }
  public getUOM(){ return StaticService.lsGetAndSync('UOM', this._UOM); }
  public unsetUOM(){ return StaticService.lsUnsetAndSync('UOM', this._UOM); }

  /* *** ******************** *** */
  /* *** SEARCH PARAM HELPERS *** */
  /* *** ******************** *** */

  public static unsecureHash(str: any): number {
    if (str == null) return 0;
    if (typeof str === 'number' && Number.isFinite(str)) return Math.floor(str);
    if (typeof str !== 'string') str = JSON.stringify(str);

    let hash = 0;
    for (let i = 0; i < str.length; i++) {
      const chr = str.charCodeAt(i);
      hash = ((hash << 5) - hash) + chr;
      hash |= 0; // Convert to 32bit integer
    }
    return hash;
  }

  public static groupBy<T>(array: T[], key: keyof T): any {
    return array.reduce((result, currentItem) => {
        const groupKey = String(StaticService.getNestedProperty(currentItem, String(key)));
        if (!result[groupKey]) {
            result[groupKey] = [];
        }
        result[groupKey].push(currentItem);
        return result;
    }, {});
  }

  public static getNestedProperty(obj: any, path: string){
    if (!obj || typeof path !== 'string') {
      return undefined;
    }
    return path.split('.').reduce((acc, prop) => acc && acc[prop], obj);
  }
  
  public static setNestedProperty(obj: any, path: string, value: any): boolean {
    if (!obj || typeof path !== 'string') {
      return false;
    }
  
    const properties = path.split('.');
    let current = obj;
  
    for (let i = 0; i < properties.length; i++) {
      const prop = properties[i];
  
      // If we're at the last property, set the value
      if (i === properties.length - 1) {
        current[prop] = value;
        return true;
      }
  
      // If the property doesn't exist, create it as an object
      if (!current[prop] || typeof current[prop] !== 'object') {
        current[prop] = {};
      }
  
      // Move to the next property in the path
      current = current[prop];
    }
  
    return false;
  }
}
