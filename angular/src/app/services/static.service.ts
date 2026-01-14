import { Injectable } from '@angular/core';
import { BehaviorSubject } from 'rxjs';
import { DataType, Step, SystemSettings, UOM } from '../models';
import { LsService } from './ls.service';

@Injectable({
  providedIn: 'root'
})
export class StaticService {

  constructor(private lsService: LsService) { }

  /* *** ********************** *** */
  /* *** SYNC + GET/SET HELPERS *** */
  /* *** ********************** *** */

  private lsSetAndSync(key: string, value:any){
    this.lsService.set(key, value);
  }

  private lsGetAndSync(key: string){
    let retVal:any = null;

    if(this.lsService.exists(key)){
      retVal = this.lsService.get(key);
    }

    return retVal;
  }

  private lsUnsetAndSync(key: string){
    if(this.lsService.exists(key)){
      this.lsService.remove(key);
    }
  }

  /* *** ***************** *** */
  /* *** GLOBALS VARIABLES *** */
  /* *** ***************** *** */

  // Steps
  private _Steps = new BehaviorSubject<Step[]>([]);
  public Steps = this._Steps.asObservable(); // observable (subscribable) object exposed externally
  public setSteps(steps: Step[]){ this.lsSetAndSync('steps', steps); }
  public getSteps(){ return this.lsGetAndSync('steps'); }
  public unsetSteps(){ return this.lsUnsetAndSync('steps'); }
  public triggerSteps(){ this._Steps.next(this.getSteps()); }

  // DataTypes
  private _DataTypes = new BehaviorSubject<DataType[]>([]);
  public DataTypes = this._DataTypes.asObservable(); // observable (subscribable) object exposed externally
  public setDataTypes(dataTypes: DataType[]){ this.lsSetAndSync('DataTypes', dataTypes); }
  public getDataTypes(){ return this.lsGetAndSync('DataTypes'); }
  public unsetDataTypes(){ return this.lsUnsetAndSync('DataTypes'); }
  public triggerDataTypes(){ this._DataTypes.next(this.getDataTypes()); }

  // System Settings
  private _SystemSettings = new BehaviorSubject<SystemSettings>({} as SystemSettings);
  public SystemSettings = this._SystemSettings.asObservable(); // observable (subscribable) object exposed externally
  public setSystemSettings(SystemSettings:SystemSettings){ this.lsSetAndSync('SystemSettings', SystemSettings); }
  public getSystemSettings(){ return this.lsGetAndSync('SystemSettings'); }
  public unsetSystemSettings(){ return this.lsUnsetAndSync('SystemSettings'); }
  public triggerSystemSettings(){ this._SystemSettings.next(this.getSystemSettings()); }
  
  // UOM
  private _UOM = new BehaviorSubject<Array<UOM>>([]);
  public UOM = this._UOM.asObservable(); // observable (subscribable) object exposed externally
  public setUOM(UOM:Array<UOM>){ this.lsSetAndSync('UOM', UOM); }
  public getUOM(){ return this.lsGetAndSync('UOM'); }
  public unsetUOM(){ return this.lsUnsetAndSync('UOM'); }
  public triggerUOM(){ this._UOM.next(this.getUOM()); }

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
