import { Injectable } from '@angular/core';

import {environment} from "../../environments/environment";
import {HttpClient, HttpHeaders} from "@angular/common/http";
import {Observable, tap} from "rxjs";
import { Block, Prompt, Report, Answer, Expression, AgSortModel, Filter, ReportParameter, Constant, Parameter, UOM, Dimension, User, Role, SystemSettings, Step, Batch, ListResponse, BatchOverviewResponse, Task, Evaluation, Similarity, PromptGroup, DataType, Worker } from "../models";
import { StaticService } from './static.service';
import { FilterModel } from 'ag-grid-community';

@Injectable({
  providedIn: 'root'
})
export class HttpService {

  constructor(private http: HttpClient, private staticService: StaticService) { }

  /* *** ***************************** *** */
  /* *** ********* ANSWERS ******* *** */
  /* *** ***************************** *** */

  public getAnswersByReportId(reportId: number): Observable<Answer[]> {
    const url:string = HttpService.prepareURL(`/api/answers/getNonDeletedByReportId/${reportId}`);
    return this.http.get<Answer[]>(url);
  }

  public getAnswerByPromptGroupAndReportId(promptGroupId: number, reportId: number): Observable<Answer[]> {
    const url:string = HttpService.prepareURL(`/api/answers/byPromptGroupAndReportId/${promptGroupId}/${reportId}`);
    return this.http.get<Answer[]>(url);
  }

  public verifyAnswer(id: number): Observable<boolean> {
    const url: string = HttpService.prepareURL(`/api/answers/toggleVerified`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<boolean>(url, JSON.stringify(id), {headers});
  }

  public saveAnswer(answer: Answer): Observable<Answer> {
    const url: string = HttpService.prepareURL(`/api/answers`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.put<Answer>(url, JSON.stringify(answer), {headers});
  }

  /* *** ***************************** *** */
  /* *** ********* BATCHES ******* *** */
  /* *** ***************************** *** */

  public getBatches(limit: number = 100, offset: number = 0): Observable<ListResponse<Batch>> {
    const url: string = HttpService.prepareURL(`/api/batches/paginate`, {limit, offset});
    return this.http.get<ListResponse<Batch>>(url);
  }

  public getBatchOverview(batchId: number, limit: number = 100, offset: number = 0): Observable<BatchOverviewResponse> {
    const url: string = HttpService.prepareURL(`/api/batches/overview`, {batchId, limit, offset});
    return this.http.get<BatchOverviewResponse>(url);
  }

  public runBatch(request: any): Observable<Batch> {
    const url: string = HttpService.prepareURL(`/api/batches/run`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<Batch>(url, JSON.stringify(request), {headers});
  }

  public cancelBatch(batchId: number): Observable<boolean> {
    const url: string = HttpService.prepareURL(`/api/batches/cancel`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<boolean>(url, JSON.stringify(batchId), {headers});
  }

  public cancelTasks(tasks: Task[]): Observable<boolean> {
    const url: string = HttpService.prepareURL(`/api/batches/cancel/tasks`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    const taskIds: number[] = tasks?.map(t => t.id) ?? [];
    return this.http.post<boolean>(url, JSON.stringify(taskIds), {headers});
  }

  /* *** ***************************** *** */
  /* *** ********* BLOCKS ******* *** */
  /* *** ***************************** *** */

  public getBlocksByReportId(reportId: number): Observable<Block[]> {
    const url: string = HttpService.prepareURL(`/api/blocks/byReportId`, {reportId});
    return this.http.get<Block[]>(url);
  }

  /* *** ***************************** *** */
  /* *** ********* CONSTANTS ******* *** */
  /* *** ***************************** *** */

  public getConstants(): Observable<Constant[]> {
    const url: string = HttpService.prepareURL(`/api/constants`);
    return this.http.get<Constant[]>(url);
  }

  public saveConstants(constants: Constant[]): Observable<Constant[]> {
    const url: string = HttpService.prepareURL(`/api/constants`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<Constant[]>(url, JSON.stringify(constants), {headers});
  }

  public deleteConstants(constants: Constant[]): Observable<void> {
    const url: string = HttpService.prepareURL(`/api/constants`);
    const body: number[] = constants?.map(e => e.id) ?? [];
    return this.http.delete<void>(url, {body});
  }

  /* *** ***************************** *** */
  /* *** ********** DATA TYPE ******** *** */
  /* *** ***************************** *** */

  public getDataTypes(): Observable<DataType[]> {
    const url: string = HttpService.prepareURL(`/api/dataTypes`);
    return this.http.get<DataType[]>(url);
  }

  /* *** ************************** *** */
  /* *** ******* EVALUATIONS ****** *** */
  /* *** ************************** *** */

  public getEvaluationByReportId(report_id: number): Observable<Evaluation[]> {
    const url:string = HttpService.prepareURL(`/api/evaluations/getNonDeletedByReportId/${report_id}`);
    return this.http.get<Evaluation[]>(url);
  }

  public verifyEvaluation(id: number): Observable<boolean> {
    const url: string = HttpService.prepareURL(`/api/evaluations/toggleVerified`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<boolean>(url, JSON.stringify(id), {headers});
  }

  public saveEvaluation(evaluation: Evaluation): Observable<Evaluation> {
    const url: string = HttpService.prepareURL(`/api/evaluations`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.put<Evaluation>(url, JSON.stringify(evaluation), {headers});
  }

  /* *** ***************************** *** */
  /* *** ********* EXPRESSIONS ******* *** */
  /* *** ***************************** *** */

  public getExpressions(): Observable<Expression[]> {
    const url: string = HttpService.prepareURL(`/api/expressions`);
    return this.http.get<Expression[]>(url);
  }

  public saveExpressions(expressions: Expression[]): Observable<Expression[]> {
    const url: string = HttpService.prepareURL(`/api/expressions`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<Expression[]>(url, JSON.stringify(expressions), {headers});
  }

  public deleteExpressions(expressions: Expression[]): Observable<void> {
    const url: string = HttpService.prepareURL(`/api/expressions`);
    const body: number[] = expressions?.map(e => e.id) ?? [];
    return this.http.delete<void>(url, {body});
  }

  /* *** ********************** *** */
  /* *** ******* FILTERS ****** *** */
  /* *** ********************** *** */

  public getFilterList(): Observable<Filter[]> {
    const url:string = HttpService.prepareURL(`/api/filters`);
    return this.http.get<Filter[]>(url);
  }

  public saveFilters(filters: Filter[]): Observable<Filter[]> {
    const url: string = HttpService.prepareURL(`/api/filters`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<Filter[]>(url, JSON.stringify(filters), {headers});
  }

  public toggleFavourite(filters: Filter[]): Observable<void> {
    const url: string = HttpService.prepareURL(`/api/filters/favourite`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    const filterIds: number[] = filters.map(filter => filter.id);
    return this.http.post<void>(url, JSON.stringify(filterIds), {headers});
  }

  public deleteFilters(filters: Filter[]): Observable<void> {
    const url: string = HttpService.prepareURL(`/api/filters`);
    const filterIds: number[] = filters.map(filter => filter.id);
    return this.http.delete<void>(url, {body: filterIds});
  }

  /* *** **************************** *** */
  /* *** ********* PARAMETERS ******* *** */
  /* *** **************************** *** */

  public getParameters(): Observable<Parameter[]> {
    const url: string = HttpService.prepareURL(`/api/parameters`);
    return this.http.get<Parameter[]>(url);
  }

  public getParametersByPromptGroup(promptGroupId: number): Observable<Parameter[]> {
    const url: string = HttpService.prepareURL(`/api/parameters/byPromptGroup/${promptGroupId}`);
    return this.http.get<Parameter[]>(url);
  }

  public saveParameters(parameters: Parameter[]): Observable<Parameter[]> {
    const url: string = HttpService.prepareURL(`/api/parameters`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<Parameter[]>(url, JSON.stringify(parameters), {headers});
  }

  public deleteParameters(parameters: Parameter[]): Observable<void> {
    const url: string = HttpService.prepareURL(`/api/parameters`);
    const body: number[] = parameters?.map(e => e.id) ?? [];
    return this.http.delete<void>(url, {body});
  }

  /* *** ********************** *** */
  /* *** ******* PROMPTS ****** *** */
  /* *** ********************** *** */

  public getPromptList(): Observable<Prompt[]> {
    const url:string = HttpService.prepareURL(`/api/prompts`);
    return this.http.get<Prompt[]>(url);
  }

  public getPromptListByPromptGroup(promptGroupId: number): Observable<Prompt[]> {
    const url:string = HttpService.prepareURL(`/api/prompts/byPromptGroup/${promptGroupId}`);
    return this.http.get<Prompt[]>(url);
  }

  public savePrompts(prompts: Prompt[]): Observable<Prompt[]> {
    const url: string = HttpService.prepareURL(`/api/prompts`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<Prompt[]>(url, JSON.stringify(prompts), {headers});
  }

  public deletePrompts(prompts: Prompt[]): Observable<void> {
    const url: string = HttpService.prepareURL(`/api/prompts`);
    const promptIds: number[] = prompts.map(prompt => prompt.id);
    return this.http.delete<void>(url, {body: promptIds});
  }

  public deletePromptOutputsByReport(reportId: number, promptId: number): Observable<boolean> {
    const url: string = HttpService.prepareURL(`/api/prompts/outputsByReport`);
    return this.http.delete<boolean>(url, {body: { reportId, promptId }});
  }

  public deletePromptOutputs(promptIds: number[]): Observable<boolean> {
    const url: string = HttpService.prepareURL(`/api/prompts/outputs`);
    return this.http.delete<boolean>(url, {body: promptIds});
  }

  /* *** **************************** *** */
  /* *** ******* PROMPT GROUPS ****** *** */
  /* *** **************************** *** */

  public getPromptGroups(): Observable<PromptGroup[]> {
    const url:string = HttpService.prepareURL(`/api/promptGroups`);
    return this.http.get<PromptGroup[]>(url);
  }

  public savePromptGroups(promptGroups: PromptGroup[]): Observable<PromptGroup[]> {
    const url: string = HttpService.prepareURL(`/api/promptGroups`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<PromptGroup[]>(url, JSON.stringify(promptGroups), {headers});
  }

  public deletePromptGroups(promptGroups: PromptGroup[]): Observable<void> {
    const url: string = HttpService.prepareURL(`/api/promptGroups`);
    const promptIds: number[] = promptGroups.map(promptGroup => promptGroup.id);
    return this.http.delete<void>(url, {body: promptIds});
  }

  /* *** ********************** *** */
  /* *** ******* REPORTS ****** *** */
  /* *** ********************** *** */

  public getReportById(report_id: number): Observable<Report> {
    const url:string = HttpService.prepareURL(`/api/reports`, { report_id });
    return this.http.get<Report>(url);
  }

  public getReports(filterModels: FilterModel, sortModels: AgSortModel[], limit: number, offset: number): Observable<ListResponse<Report>> {
    const url:string = HttpService.prepareURL(`/api/reports`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<ListResponse<Report>>(url, JSON.stringify({filterModels, sortModels, offset, limit}), {headers});
  }

  public downloadReport(report_id: number): Observable<any> {
    const url:string = HttpService.prepareURL(`/api/reports/download`, { report_id });
    return this.http.get<any>(url, { responseType: 'blob' as 'json' });
  }

  public postPDF(pdf: File): Observable<string> {
    const url:string = HttpService.prepareURL(`/api/reports/upload`);
    const formData = new FormData();
    formData.append('pdf', pdf);
    return this.http.post<string>(url, formData);
  }

  public saveReports(reports: Report[]): Observable<Report[]> {
    const url: string = HttpService.prepareURL(`/api/reports/save`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<Report[]>(url, JSON.stringify(reports), {headers});
  }

  public checkIfPDFExists(pdfNames: string[]): Observable<Report[]> {
    const url: string = HttpService.prepareURL(`/api/reports/exists`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<Report[]>(url, JSON.stringify(pdfNames), {headers});
  }

  public rescanDrive(): Observable<void> {
    const url: string = HttpService.prepareURL(`/api/reports/rescan`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<void>(url, null, {headers});
  }

  public deleteReports(reports: Report[]): Observable<void> {
    const url: string = HttpService.prepareURL(`/api/reports`);
    const reportIds: number[] = reports.map(report => report.id);
    return this.http.delete<void>(url, {body: reportIds});
  }

  /* *** ******************************** *** */
  /* *** ******* REPORT PARAMETERS ****** *** */
  /* *** ******************************** *** */

  public getReportParametersByReportId(report_id: number): Observable<ReportParameter[]> {
    const url:string = HttpService.prepareURL(`/api/reportParameters/getNonDeletedByReportId/${report_id}`);
    return this.http.get<ReportParameter[]>(url);
  }

  public getReportParametersByPromptGroupAndReportId(promptGroupId: number, reportId: number): Observable<ReportParameter[]> {
    const url:string = HttpService.prepareURL(`/api/reportParameters/byPromptGroupAndReportId/${promptGroupId}/${reportId}`);
    return this.http.get<ReportParameter[]>(url);
  }

  public verifyReportParameter(id: number): Observable<boolean> {
    const url: string = HttpService.prepareURL(`/api/reportParameters/toggleVerified`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<boolean>(url, JSON.stringify(id), {headers});
  }

  public saveReportParameter(reportParameters: ReportParameter[]): Observable<ReportParameter[]> {
    const url: string = HttpService.prepareURL(`/api/reportParameters`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<ReportParameter[]>(url, JSON.stringify(reportParameters), {headers});
  }

  /* *** *************************** *** */
  /* *** ******* SIMILARITIES ****** *** */
  /* *** *************************** *** */

  public getSimilaritiesByReportId(promptId: number, reportId: number): Observable<Similarity[]> {
    const url:string = HttpService.prepareURL(`/api/similarities/getByPromptAndReportId/${promptId}/${reportId}`);
    return this.http.get<Similarity[]>(url);
  }

  /* *** *************************** *** */
  /* *** ********** STEPS ********** *** */
  /* *** *************************** *** */

  public getAllSteps(): Observable<Step[]> {
    if(this.staticService?.getSteps()?.length){
      setTimeout(() => this.staticService.triggerSteps());
      return this.staticService.Steps;
    }

    const url: string = HttpService.prepareURL(`/api/steps`);
    return this.http.get<Step[]>(url).pipe(tap(steps => {
      this.staticService.setSteps(steps);
    }));
  }

  /* *** *************************** *** */
  /* *** ********** TASKS ********** *** */
  /* *** *************************** *** */

  public toggleReviewedTask(id: number): Observable<boolean> {
    const url: string = HttpService.prepareURL(`/api/tasks/toggleReviewed`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<boolean>(url, JSON.stringify(id), {headers});
  }

  /* *** ********************************* *** */
  /* *** ********* UOM DIMENSIONS ******** *** */
  /* *** ********************************* *** */

  public getDimensions(): Observable<Dimension[]> {
    const url: string = HttpService.prepareURL(`/api/dimensions`);
    return this.http.get<Dimension[]>(url);
  }

  public saveDimensions(dimensions: Dimension[]): Observable<Dimension[]> {
    const url: string = HttpService.prepareURL(`/api/dimensions`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<Dimension[]>(url, JSON.stringify(dimensions), {headers});
  }

  public deleteDimensions(dimensions: Dimension[]): Observable<void> {
    const url: string = HttpService.prepareURL(`/api/dimensions`);
    const body = dimensions?.map(dimension => dimension.id) ?? [];
    return this.http.delete<void>(url, {body});
  }

  /* *** *********************** *** */
  /* *** ********* UOMS ******** *** */
  /* *** *********************** *** */

  public getUOMs(): Observable<UOM[]> {
    if(this.staticService?.getUOM()?.length){
      setTimeout(() => this.staticService.triggerUOM());
      return this.staticService.UOM;
    }

    const url: string = HttpService.prepareURL(`/api/uoms`);
    return this.http.get<UOM[]>(url).pipe(tap(uoms => {
      this.staticService.setUOM(uoms);
    }));
  }

  public saveUOMs(uoms: UOM[]): Observable<UOM[]> {
    const url: string = HttpService.prepareURL(`/api/uoms`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<UOM[]>(url, JSON.stringify(uoms), {headers}).pipe(tap((saved: UOM[]) => {
      let cache = this.staticService.getUOM();
      let cacheIndexMap: Map<number, number> = new Map();
      for(let i = 0; i < cache.length; i++){
        cacheIndexMap.set(cache[i].id, i);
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
    const url: string = HttpService.prepareURL(`/api/uoms`);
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

  /* *** ************************ *** */
  /* *** ********* USERS ******** *** */
  /* *** ************************ *** */

  public getAllUsers(): Observable<User[]> {
    const url: string = HttpService.prepareURL(`/api/auth/users`);
    return this.http.get<User[]>(url);
  }

  public getRoles(): Observable<Role[]> {
    const url: string = HttpService.prepareURL(`/api/auth/roles`);
    return this.http.get<Role[]>(url);
  }

  public saveUser(user: any): Observable<User> {
    const url: string = HttpService.prepareURL(`/api/auth`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<User>(url, JSON.stringify(user), {headers});
  }

  public changePassword(user: any): Observable<User> {
    const url: string = HttpService.prepareURL(`/api/auth`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.put<User>(url, JSON.stringify(user), {headers});
  }

  public deleteUser(user: User): Observable<void> {
    const url: string = HttpService.prepareURL(`/api/auth`);
    return this.http.delete<void>(url, {body: user.id});
  }

  /* *** ********************************** *** */
  /* *** ********* SYSTEM SETTINGS ******** *** */
  /* *** ********************************** *** */

  public getSystemSettings(): Observable<SystemSettings> {
    if(!!this.staticService?.getSystemSettings()){
      setTimeout(() => this.staticService.triggerSystemSettings())
      return this.staticService.SystemSettings;
    }

    const url: string = HttpService.prepareURL(`/api/system`);
    return this.http.get<SystemSettings>(url).pipe(tap(systemSettings => {
      this.staticService.setSystemSettings(systemSettings);
    }));
  }

  public getWorkers(): Observable<Worker[]> {
    const url: string = HttpService.prepareURL(`/api/system/workers`);
    return this.http.get<Worker[]>(url);
  }

  /* *** ********************** *** */
  /* *** ******* HELPERS ****** *** */
  /* *** ********************** *** */

  public static prepareURL(url:string, query: string | Record<string, any> = null): string {
    if(typeof query === "object") query = HttpService.objectToQueryString(query);
    url = url.replace(/\/null/g, "").replace(/[?|\/]*$/g,"") + ((typeof query !== "undefined") ? `?${query}` : '');
    if(url.indexOf("undefined") != -1) throw new Error("Undefined route param");
    return window.location.protocol + "//" + environment.API_HOST + url;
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
