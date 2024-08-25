import { Injectable } from '@angular/core';

import {environment} from "../../environments/environment";
import {HttpClient, HttpHeaders} from "@angular/common/http";
import {Observable, tap} from "rxjs";
import { Prompt, ReportListResponse, Report, StaticData, Similarity, Answer, MathData, Expression, Evaluation, AgSortModel, Filter, ListQuery, ReportParameter, Constant, Parameter, UOM, Dimension} from "../models";
import { StaticService } from './static.service';
import { FilterModel } from 'ag-grid-community';

@Injectable({
  providedIn: 'root'
})
export class HttpService {

  constructor(private http: HttpClient, private staticService: StaticService) { }

  /* *** ***************************** *** */
  /* *** ********* CONSTANTS ******* *** */
  /* *** ***************************** *** */

  public getConstants(): Observable<Constant[]> {
    const url: string = HttpService.prepareSpringURL(`/api/constants`);
    return this.http.get<Constant[]>(url);
  }

  public saveConstants(constants: Constant[]): Observable<Constant[]> {
    const url: string = HttpService.prepareSpringURL(`/api/constants`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<Constant[]>(url, JSON.stringify(constants), {headers});
  }

  public deleteConstants(constants: Constant[]): Observable<void> {
    const url: string = HttpService.prepareSpringURL(`/api/constants`);
    const body: number[] = constants?.map(e => e.id) ?? [];
    return this.http.delete<void>(url, {body});
  }

  /* *** ***************************** *** */
  /* *** ********* EXPRESSIONS ******* *** */
  /* *** ***************************** *** */

  public getExpressions(): Observable<Expression[]> {
    const url: string = HttpService.prepareSpringURL(`/api/expressions`);
    return this.http.get<Expression[]>(url);
  }

  public saveExpressions(expressions: Expression[]): Observable<Expression[]> {
    const url: string = HttpService.prepareSpringURL(`/api/expressions`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<Expression[]>(url, JSON.stringify(expressions), {headers});
  }

  public deleteExpressions(expressions: Expression[]): Observable<void> {
    const url: string = HttpService.prepareSpringURL(`/api/expressions`);
    const body: number[] = expressions?.map(e => e.id) ?? [];
    return this.http.delete<void>(url, {body});
  }

  public testExpressions(availableVariables: {[key: string]: number}, expressionsMap: {[key: string]: Expression}): Observable<{[key: string]: Evaluation}> {
    const req = { availableVariables, expressionsMap };
    const url: string = HttpService.prepareSpringURL(`/api/expressions/test`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<{[key: string]: Evaluation}>(url, JSON.stringify(req), {headers});
  }

  /* *** ********************** *** */
  /* *** ******* FILTERS ****** *** */
  /* *** ********************** *** */

  public getFilterList(): Observable<Filter[]> {
    const url:string = HttpService.prepareSpringURL(`/api/filters`);
    return this.http.get<Filter[]>(url);
  }

  public saveFilters(filters: Filter[]): Observable<Filter[]> {
    const url: string = HttpService.prepareSpringURL(`/api/filters`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<Filter[]>(url, JSON.stringify(filters), {headers});
  }

  public toggleFavourite(filters: Filter[]): Observable<void> {
    const url: string = HttpService.prepareSpringURL(`/api/filters/favourite`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    const filterIds: number[] = filters.map(filter => filter.id);
    return this.http.post<void>(url, JSON.stringify(filterIds), {headers});
  }

  public deleteFilters(filters: Filter[]): Observable<void> {
    const url: string = HttpService.prepareSpringURL(`/api/filters`);
    const filterIds: number[] = filters.map(filter => filter.id);
    return this.http.delete<void>(url, {body: filterIds});
  }

  /* *** ********************** *** */
  /* *** ********* MATH ******* *** */
  /* *** ********************** *** */

  public getMathData(): Observable<MathData> {
    const url: string = HttpService.prepareSpringURL(`/api/mathData`);
    return this.http.get<MathData>(url);
  }

  public saveMathData(mathData: MathData): Observable<MathData> {
    const url: string = HttpService.prepareSpringURL(`/api/mathData`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<MathData>(url, JSON.stringify(mathData), {headers});
  }

  public deleteMathData(mathData: MathData): Observable<void> {
    const url: string = HttpService.prepareSpringURL(`/api/mathData`);
    const body = {
      constantIds: mathData.constants?.map(c => c.id) ?? [],
      parameterIds: mathData.parameters?.map(p => p.id) ?? [],
      expressionIds: mathData.expressions?.map(e => e.id) ?? []
    };
    return this.http.delete<void>(url, {body});
  }

  /* *** **************************** *** */
  /* *** ********* PARAMETERS ******* *** */
  /* *** **************************** *** */

  public getParameters(): Observable<Parameter[]> {
    const url: string = HttpService.prepareSpringURL(`/api/parameters`);
    return this.http.get<Parameter[]>(url);
  }

  public saveParameters(parameters: Parameter[]): Observable<Parameter[]> {
    const url: string = HttpService.prepareSpringURL(`/api/parameters`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<Parameter[]>(url, JSON.stringify(parameters), {headers});
  }

  public deleteParameters(parameters: Parameter[]): Observable<void> {
    const url: string = HttpService.prepareSpringURL(`/api/parameters`);
    const body: number[] = parameters?.map(e => e.id) ?? [];
    return this.http.delete<void>(url, {body});
  }

  /* *** ********************** *** */
  /* *** ******* PROMPTS ****** *** */
  /* *** ********************** *** */

  public getPromptList(): Observable<Prompt[]> {
    const url:string = HttpService.prepareSpringURL(`/api/prompts`);
    return this.http.get<Prompt[]>(url);
  }

  public savePrompts(prompts: Prompt[]): Observable<Prompt[]> {
    const url: string = HttpService.prepareSpringURL(`/api/prompts`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<Prompt[]>(url, JSON.stringify(prompts), {headers});
  }

  public deletePrompts(prompts: Prompt[]): Observable<void> {
    const url: string = HttpService.prepareSpringURL(`/api/prompts`);
    const promptIds: number[] = prompts.map(prompt => prompt.id);
    return this.http.delete<void>(url, {body: promptIds});
  }

  /* *** ********************** *** */
  /* *** ******* REPORTS ****** *** */
  /* *** ********************** *** */

  public getReports(filterModels: FilterModel, sortModels: AgSortModel[], offset: number, limit: number): Observable<ReportListResponse> {
    const url:string = HttpService.prepareSpringURL(`/api/reports`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<ReportListResponse>(url, JSON.stringify({filterModels, sortModels, offset, limit}), {headers});
  }

  public getReportResults(report_id: number): Observable<Report> {
    const url:string = HttpService.prepareSpringURL(`/api/similarities`, { report_id });
    return this.http.get<Report>(url);
  }

  public downloadReport(report_id: number): Observable<any> {
    const url:string = HttpService.prepareSpringURL(`/api/reports/download`, { report_id });
    return this.http.get<any>(url, { responseType: 'blob' as 'json' });
  }

  public postPDFs(pdfs: any): Observable<any> {
    const url:string = HttpService.prepareSpringURL(`/api/reports/upload`);

    const formData = new FormData();
    for (let i = 0; i < pdfs.length; i++) {
      formData.append('pdfs', pdfs[i]);
    }

    return this.http.post<any>(url, formData);
  }

  public evaluateSelectedReports(reports: Report[]): Observable<Report[]> {
    const url: string = HttpService.prepareSpringURL(`/api/reports/evaluate`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<Report[]>(url, JSON.stringify(reports), {headers});
  }

  public evaluateAllReports(listQUery: ListQuery): Observable<Report[]> {
    const url: string = HttpService.prepareSpringURL(`/api/reports/evaluate/all`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<Report[]>(url, JSON.stringify(listQUery), {headers});
  }

  public saveReports(reports: Report[]): Observable<Report[]> {
    const url: string = HttpService.prepareSpringURL(`/api/reports/save`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<Report[]>(url, JSON.stringify(reports), {headers});
  }

  public checkIfPDFExists(pdfNames: string[]): Observable<Report[]> {
    const url: string = HttpService.prepareSpringURL(`/api/reports/exists`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<Report[]>(url, JSON.stringify(pdfNames), {headers});
  }

  public searchPDF(report_id: number, prompt: string): Observable<Similarity[]> {
    const url: string = HttpService.prepareFlaskURL(`/api/searchPDF`, { report_id, prompt });
    return this.http.get<Similarity[]>(url);
  }

  public deleteReports(reports: Report[]): Observable<void> {
    const url: string = HttpService.prepareSpringURL(`/api/reports`);
    const reportIds: number[] = reports.map(report => report.id);
    return this.http.delete<void>(url, {body: reportIds});
  }

  /* *** ******************************** *** */
  /* *** ******* REPORT PARAMETERS ****** *** */
  /* *** ******************************** *** */

  public saveReportParameter(reportParameters: ReportParameter[]): Observable<ReportParameter[]> {
    const url: string = HttpService.prepareSpringURL(`/api/reportParameters`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<ReportParameter[]>(url, JSON.stringify(reportParameters), {headers});
  }

  /* *** *************************** *** */
  /* *** ******* SIMILARITIES ****** *** */
  /* *** *************************** *** */

  public deleteSimilaritiesAndAnswers(similarities: Similarity[], answer: Answer): Observable<void> {
    const url: string = HttpService.prepareSpringURL(`/api/similarities`);
    const similarityIds: number[] = similarities.map(s => s.id);
    const answerId: number = answer ? answer.id : null;
    return this.http.delete<void>(url, {body: { similarityIds, answerId }});
  }

  /* *** ********************** *** */
  /* *** ******* STATICS ****** *** */
  /* *** ********************** *** */

  public getStaticData(): Observable<StaticData> {
    const url: string = HttpService.prepareSpringURL(`/api/staticData`);
    return this.http.get<StaticData>(url).pipe(tap(staticData => {
      this.staticService.setCurrencies(staticData.currencies);
      this.staticService.setLocations(staticData.locations);
      this.staticService.setUOM(staticData.uoms);
    }));
  }

  public saveStaticData(staticData: StaticData): Observable<StaticData> {
    const url: string = HttpService.prepareSpringURL(`/api/staticData`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<StaticData>(url, JSON.stringify(staticData), {headers});
  }

  public deleteStaticData(staticData: StaticData): Observable<void> {
    const url: string = HttpService.prepareSpringURL(`/api/staticData`);
    const body = {
      currencyIds: staticData.currencies?.map(c => c.id) ?? [],
      locationIds: staticData.locations?.map(l => l.id) ?? [],
      uomIds: staticData.uoms?.map(uom => uom.id) ?? []
    };
    return this.http.delete<void>(url, {body});
  }

  /* *** ********************************* *** */
  /* *** ********* UOM DIMENSIONS ******** *** */
  /* *** ********************************* *** */

  public getDimensions(): Observable<Dimension[]> {
    const url: string = HttpService.prepareSpringURL(`/api/dimensions`);
    return this.http.get<Dimension[]>(url);
  }

  public saveDimensions(dimensions: Dimension[]): Observable<Dimension[]> {
    const url: string = HttpService.prepareSpringURL(`/api/dimensions`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<Dimension[]>(url, JSON.stringify(dimensions), {headers});
  }

  public deleteDimensions(dimensions: Dimension[]): Observable<void> {
    const url: string = HttpService.prepareSpringURL(`/api/dimensions`);
    const body = dimensions?.map(dimension => dimension.id) ?? [];
    return this.http.delete<void>(url, {body});
  }

  /* *** *********************** *** */
  /* *** ********* UOMS ******** *** */
  /* *** *********************** *** */

  public getUOMs(): Observable<UOM[]> {
    if(this.staticService?.getUOM()?.length){
      setTimeout(() => {
        this.staticService.triggerUOM();
      });
      return this.staticService.UOM;
    }

    const url: string = HttpService.prepareSpringURL(`/api/uoms`);
    return this.http.get<UOM[]>(url).pipe(tap(uoms => {
      this.staticService.setUOM(uoms);
    }));
  }

  public saveUOMs(uoms: UOM[]): Observable<UOM[]> {
    const url: string = HttpService.prepareSpringURL(`/api/uoms`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<UOM[]>(url, JSON.stringify(uoms), {headers}).pipe(tap((saved: UOM[]) => {
      let cache = this.staticService.getUOM();
      let cacheIndexMap: Map<number, number>;
      for(let i = 0; i < cache.length; i++){
        cacheIndexMap.set(cache[i], i);
      }

      saved.forEach((newUOM) => {
        if(cacheIndexMap.has(newUOM.id)){
          cache.splice(cacheIndexMap.get(newUOM.id),1)
        }
        cache.push(newUOM);
      });

      cache.sort((a, b) => a.dimensionId == b.dimensionId ? (a.name > b.name) : (a.dimensionId > b.dimensionId));

      this.staticService.setUOM(cache);
    }));
  }

  public deleteUOMs(uoms: UOM[]): Observable<void> {
    const url: string = HttpService.prepareSpringURL(`/api/uoms`);
    const body = uoms?.map(uom => uom.id) ?? [];
    return this.http.delete<void>(url, {body}).pipe(tap(() => {
      const oldCache = this.staticService.getUOM();
      let newCache = [];
      oldCache.forEach((oldUOM) => {
        if(!body.includes(oldUOM.id)){
          newCache.push(oldUOM);
        }
      });
      this.staticService.setUOM(newCache);
    }));
  }

  /* *** ********************** *** */
  /* *** ******* HELPERS ****** *** */
  /* *** ********************** *** */

  private static prepareFlaskURL(url:string, query: string | Record<string, any> = null): string {
    return environment.FLASK_API_BASE_URL + this.prepareURL(url, query);
  }

  private static prepareSpringURL(url:string, query: string | Record<string, any> = null): string {
    return environment.SPRING_API_BASE_URL + this.prepareURL(url, query);
  }

  private static prepareURL(url:string, query: string | Record<string, any> = null): string {
    if(typeof query === "object") query = HttpService.objectToQueryString(query);
    url = url.replace(/\/null/g, "").replace(/[?|\/]*$/g,"") + ((typeof query !== "undefined") ? `?${query}` : '');
    if(url.indexOf("undefined") != -1) throw new Error("Undefined route param");
    return url;
  }

  private static objectToQueryString(obj: Record<string, any>): string {
    const queryParams: string[] = [];

    const serializeValue = (value: any, prefix = ''): void => {
      if (Array.isArray(value)) {
        value.forEach((item: any) => {
          serializeValue(item, `${prefix}[]`);
        });
      } else if (typeof value === 'object') {
        for (const key in value) {
          if (value.hasOwnProperty(key)) {
            const nestedValue = value[key];
            serializeValue(nestedValue, `${prefix}[${key}]`);
          }
        }
      } else {
        const encodedKey = encodeURIComponent(prefix);
        const encodedValue = encodeURIComponent(value);
        queryParams.push(`${encodedKey}=${encodedValue}`);
      }
    };

    for (const key in obj) {
      if (obj.hasOwnProperty(key)) {
        const value = obj[key];
        serializeValue(value, key);
      }
    }

    return queryParams.join('&');
  }
}
