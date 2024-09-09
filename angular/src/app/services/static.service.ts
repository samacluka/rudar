import { Injectable } from '@angular/core';
import { BehaviorSubject } from 'rxjs';
import { SystemSettings, UOM } from '../models';
import { LsService } from './ls.service';

@Injectable({
  providedIn: 'root'
})
export class StaticService {

  constructor(private lsService: LsService) { }

  /* *** ********************** *** */
  /* *** SYNC + GET/SET HELPERS *** */
  /* *** ********************** *** */

  private lsSetAndSync(key: string, value:any, behaviourSubject:BehaviorSubject<any> = null){
    if(behaviourSubject != null) behaviourSubject.next(value);
    return this.lsService.set(key, value);
  }

  private lsGetAndSync(key: string){
    let retVal:any = null;

    if(this.lsService.exists(key)){
      retVal = this.lsService.get(key);
    }

    return retVal;
  }

  private lsUnsetAndSync(key: string, behaviourSubject:BehaviorSubject<any> = null){
    if(this.lsService.exists(key)){
      this.lsService.remove(key);
    }

    if(behaviourSubject != null) behaviourSubject.next(null);
  }

  /* *** ***************** *** */
  /* *** GLOBALS VARIABLES *** */
  /* *** ***************** *** */
  
  // UOM
  private _UOM = new BehaviorSubject<Array<UOM>>([]);
  public UOM = this._UOM.asObservable(); // observable (subscribable) object exposed externally
  public setUOM(UOM:Array<UOM>){ this.lsSetAndSync('UOM', UOM, this._UOM); }
  public getUOM(){ return this.lsGetAndSync('UOM'); }
  public unsetUOM(){ return this.lsUnsetAndSync('UOM', this._UOM); }
  public triggerUOM(){ this._UOM.next(this.getUOM()); }

  private _SystemSettings = new BehaviorSubject<SystemSettings>({} as SystemSettings);
  public SystemSettings = this._SystemSettings.asObservable(); // observable (subscribable) object exposed externally
  public setSystemSettings(SystemSettings:SystemSettings){ this.lsSetAndSync('SystemSettings', SystemSettings, this._SystemSettings); }
  public getSystemSettings(){ return this.lsGetAndSync('SystemSettings'); }
  public unsetSystemSettings(){ return this.lsUnsetAndSync('SystemSettings', this._SystemSettings); }
  public triggerSystemSettings(){ this._SystemSettings.next(this.getSystemSettings()); }

  /* *** ******************** *** */
  /* *** SEARCH PARAM HELPERS *** */
  /* *** ******************** *** */

  public static unsecureHash(obj: any): number {
    const str = JSON.stringify(obj);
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

  public static getNestedProperty(obj: any, path: string): any {
    if (!obj || typeof path !== 'string') {
      return undefined;
    }
    return path.split('.').reduce((acc, prop) => acc && acc[prop], obj);
  }
  
  public static setNestedProperty<T>(obj: T, path: string, value: any): T {
    if (!obj || typeof path !== 'string') {
      return obj;
    }
  
    const properties = path.split('.');
    let current = obj;
  
    for (let i = 0; i < properties.length; i++) {
      const prop = properties[i];
  
      // If we're at the last property, set the value
      if (i === properties.length - 1) {
        current[prop] = value;
        return obj;
      }
  
      // If the property doesn't exist, create it as an object
      if (!current[prop] || typeof current[prop] !== 'object') {
        current[prop] = {};
      }
  
      // Move to the next property in the path
      current = current[prop];
    }
  
    return obj;
  }
}
