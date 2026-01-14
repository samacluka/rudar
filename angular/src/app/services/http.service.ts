import { Injectable } from '@angular/core';
import { environment } from "../../environments/environment";
import { HttpClient, HttpHeaders } from "@angular/common/http";
import { Observable, tap } from "rxjs";
import { Block, Prompt, Report, Answer, Expression, AgSortModel, Filter, ReportParameter, Constant, Parameter, UOM, Dimension, User, Role, SystemSettings, Step, Batch, ListResponse, BatchOverviewResponse, Task, Evaluation, Similarity, PromptGroup, DataType, Worker, UserDTO, RunBatchRequest, Conversion, ListQuery } from "../models";
import { StaticService } from './static.service';
import { FilterModel } from 'ag-grid-community';

@Injectable({
  providedIn: 'root'
})
export class HttpService {

  constructor(private http: HttpClient, private staticService: StaticService) {}

  private get<T>(path: string, params: {[key: string]: any} = { deleted: false }): Observable<T> {
    const url:string = HttpService.prepareURL(`/api/${path}`, params);
    return this.http.get<T>(url);
  }

  private getList<T>(path: string, params: {[key: string]: any} = { deleted: false }): Observable<T[]> {
    const url:string = HttpService.prepareURL(`/api/${path}`, params);
    return this.http.get<T[]>(url);
  }

  private getWithCache<T>(path: string, obs: Observable<T>, getter: Function, setter: Function, trigger: Function): Observable<T> {
    const cached = getter();
    if(!!cached || cached?.length){
      setTimeout(trigger);
      return obs;
    }

    return this.get(path).pipe(tap((vals: T) => setter(vals)));
  }

  private save<T>(path: string, entity: T): Observable<T> {
    const url: string = HttpService.prepareURL(`/api/${path}`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.put<T>(url, JSON.stringify(entity), {headers});
  }

  private saveList<T>(path: string, entities: T[]): Observable<T[]> {
    const url: string = HttpService.prepareURL(`/api/${path}`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<T[]>(url, JSON.stringify(entities), {headers});
  }

  private deleteCustomBody(path: string, body: any): Observable<boolean> {
    const url: string = HttpService.prepareURL(`/api/${path}`);
    return this.http.delete<boolean>(url, {body});
  }

  private delete = <T extends {id: number}>(path: string, entity: T): Observable<boolean> => this.deleteCustomBody(path, entity.id);
  private deleteList = <T extends {id: number}>(path: string, entities: T[]): Observable<boolean> => this.deleteCustomBody(path, entities?.map(e => e.id) ?? []);

  private toggle(path: string, body: any): Observable<boolean> {
    const url: string = HttpService.prepareURL(`/api/${path}`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<boolean>(url, JSON.stringify(body), {headers});
  }

  /* *** ***************************** *** */
  /* *** ********* ANSWERS *********** *** */
  /* *** ***************************** *** */

  public getAnswersByReportId = (reportId: number): Observable<Answer[]> => this.getList('answers', {'deleted': false, reportId});
  public getAnswerByPromptGroupAndReportId = (promptGroupId: number, reportId: number): Observable<Answer[]> => this.getList('answers', {promptGroupId, reportId});
  public saveAnswer = (answer: Answer): Observable<Answer> => this.save('answers', answer);
  public verifyAnswer = (id: number): Observable<boolean> => this.toggle('answers/toggleVerified', id);

  /* *** ***************************** *** */
  /* *** ********* BATCHES *********** *** */
  /* *** ***************************** *** */

  public getBatches = (limit: number = 100, offset: number = 0): Observable<ListResponse<Batch>> => this.get('batches', {limit, offset});
  public getBatchOverview = (batchId: number, limit: number = 100, offset: number = 0): Observable<BatchOverviewResponse> => this.get('batches/overview', {batchId, limit, offset});

  public runBatch(request: RunBatchRequest): Observable<Batch> {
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
  /* *** ********* BLOCKS ************ *** */
  /* *** ***************************** *** */

  public getBlocksByReportId = (reportId: number): Observable<Block[]> => this.getList('blocks', {'deleted': false, reportId});

  /* *** ***************************** *** */
  /* *** ********* CONSTANTS ********* *** */
  /* *** ***************************** *** */

  public getConstants = (): Observable<Constant[]> => this.getList('constants');
  public saveConstants = (constants: Constant[]): Observable<Constant[]> => this.saveList('constants', constants);
  public deleteConstants = (constants: Constant[]): Observable<boolean> => this.deleteList('constants', constants);

  /* *** ********************************* *** */
  /* *** *********** CONVERSIONS ********* *** */
  /* *** ********************************* *** */

  public getConversions = (): Observable<Conversion[]> => this.getList('conversions');
  public saveConversions = (Conversions: Conversion[]): Observable<Conversion[]> => this.saveList('conversions', Conversions);
  public deleteConversions = (Conversions: Conversion[]): Observable<boolean> => this.deleteList('conversions', Conversions);

  /* *** ***************************** *** */
  /* *** ********** DATA TYPE ******** *** */
  /* *** ***************************** *** */

  public getDataTypes = (): Observable<DataType[]> => this.getWithCache('dataTypes', this.staticService.DataTypes, this.staticService.getDataTypes.bind(this.staticService), this.staticService.setDataTypes.bind(this.staticService), this.staticService.triggerDataTypes.bind(this.staticService));

  /* *** ************************** *** */
  /* *** ******* EVALUATIONS ****** *** */
  /* *** ************************** *** */

  public getEvaluationByReportId = (reportId: number): Observable<Evaluation[]> => this.getList('evaluations', {deleted: false, reportId});
  public saveEvaluation = (evaluation: Evaluation): Observable<Evaluation> => this.save('evaluations', evaluation);

  public verifyEvaluation = (id: number): Observable<boolean> => this.toggle('evaluations/toggleVerified', id);

  /* *** ***************************** *** */
  /* *** ********* EXPRESSIONS ******* *** */
  /* *** ***************************** *** */

  public getExpressions = (): Observable<Expression[]> => this.getList('expressions');
  public saveExpressions = (expressions: Expression[]): Observable<Expression[]> => this.saveList('expressions', expressions);
  public deleteExpressions = (expressions: Expression[]): Observable<boolean> => this.deleteList('expressions', expressions);

  /* *** ********************** *** */
  /* *** ******* FILTERS ****** *** */
  /* *** ********************** *** */

  public getFilterList = (): Observable<Filter[]> => this.getList('filters');
  public saveFilters = (filters: Filter[]): Observable<Filter[]> => this.saveList('filters', filters);
  public deleteFilters = (filters: Filter[]): Observable<boolean> => this.deleteList('filters', filters);
  public toggleFavourite = (filters: Filter[]): Observable<boolean> => this.toggle('filters/favourite', filters.map(filter => filter.id));

  /* *** **************************** *** */
  /* *** ********* PARAMETERS ******* *** */
  /* *** **************************** *** */

  public getParameters = (promptGroupId: number = null): Observable<Parameter[]> => this.getList('parameters', { deleted: false, promptGroupId });
  public saveParameters = (parameters: Parameter[]): Observable<Parameter[]> => this.saveList('parameters', parameters); 
  public deleteParameters = (parameters: Parameter[]): Observable<boolean> => this.deleteList('parameters', parameters);

  /* *** ********************** *** */
  /* *** ******* PROMPTS ****** *** */
  /* *** ********************** *** */

  public getPrompts = (promptGroupId: number = null): Observable<Prompt[]> => this.getList('prompts', { deleted: false, promptGroupId }); 
  public savePrompts = (prompts: Prompt[]): Observable<Prompt[]> => this.saveList('prompts', prompts);
  public deletePrompts = (prompts: Prompt[]): Observable<boolean> => this.deleteList('prompts', prompts);
  public deletePromptOutputsByReport = (reportId: number, promptId: number): Observable<boolean> => this.deleteCustomBody('prompts/outputs', { reportId, promptIds: [promptId] });
  public deletePromptOutputs = (promptIds: number[]): Observable<boolean> => this.deleteCustomBody('prompts/outputs', {promptIds});

  /* *** **************************** *** */
  /* *** ******* PROMPT GROUPS ****** *** */
  /* *** **************************** *** */

  public getPromptGroups = (): Observable<PromptGroup[]> => this.getList('promptGroups');
  public savePromptGroups = (promptGroups: PromptGroup[]): Observable<PromptGroup[]> => this.saveList('promptGroups', promptGroups);
  public deletePromptGroups = (promptGroups: PromptGroup[]): Observable<boolean> => this.deleteList('promptGroups', promptGroups);

  /* *** ********************** *** */
  /* *** ******* REPORTS ****** *** */
  /* *** ********************** *** */

  public getReportById = (reportId: number): Observable<Report> => this.get('reports', { reportId });

  public getReports = (filterModels: FilterModel, sortModels: AgSortModel[], limit: number, offset: number): Observable<ListResponse<Report>> => {
    const req: ListQuery = {filterModels, sortModels, offset, limit} as ListQuery;
    const url: string = HttpService.prepareURL(`/api/reports/getList`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.post<ListResponse<Report>>(url, JSON.stringify(req), {headers});
  }
  
  public saveReports = (reports: Report[]): Observable<Report[]> => this.saveList('reports', reports);
  public deleteReports = (reports: Report[]): Observable<boolean> => this.deleteList('reports', reports);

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

  /* *** ******************************** *** */
  /* *** ******* REPORT PARAMETERS ****** *** */
  /* *** ******************************** *** */

  public getReportParametersByReportId = (reportId: number): Observable<ReportParameter[]> => this.getList('reportParameters', {deleted: false, reportId});
  public getReportParametersByPromptGroupAndReportId = (promptGroupId: number, reportId: number): Observable<ReportParameter[]> => this.getList('reportParameters', {promptGroupId, reportId}); 
  public saveReportParameter = (reportParameters: ReportParameter[]): Observable<ReportParameter[]> => this.saveList('reportParameters', reportParameters);
  public verifyReportParameter = (id: number): Observable<boolean> => this.toggle('reportParameters/toggleVerified', id);

  /* *** *************************** *** */
  /* *** ******* SIMILARITIES ****** *** */
  /* *** *************************** *** */

  public getSimilaritiesByReportId = (promptId: number, reportId: number): Observable<Similarity[]> => this.getList('similarities', { promptId, reportId });

  /* *** *************************** *** */
  /* *** ********** STEPS ********** *** */
  /* *** *************************** *** */

  public getAllSteps =(): Observable<Step[]> => this.getWithCache('steps', this.staticService.Steps, this.staticService.getSteps.bind(this.staticService), this.staticService.setSteps.bind(this.staticService), this.staticService.triggerSteps.bind(this.staticService));

  /* *** *************************** *** */
  /* *** ********** TASKS ********** *** */
  /* *** *************************** *** */

  public toggleReviewedTask = (id: number): Observable<boolean> => this.toggle('tasks/toggleReviewed', id);

  /* *** ********************************* *** */
  /* *** ********* UOM DIMENSIONS ******** *** */
  /* *** ********************************* *** */

  public getDimensions = (): Observable<Dimension[]> => this.getList('dimensions');
  public saveDimensions = (dimensions: Dimension[]): Observable<Dimension[]> => this.saveList('dimensions', dimensions);
  public deleteDimensions = (dimensions: Dimension[]): Observable<boolean> => this.deleteList('dimensions', dimensions);

  /* *** *********************** *** */
  /* *** ********* UOMS ******** *** */
  /* *** *********************** *** */

  
  public getUOMs = (): Observable<UOM[]> => this.getWithCache('uoms', this.staticService.UOM, this.staticService.getUOM.bind(this.staticService), this.staticService.setUOM.bind(this.staticService), this.staticService.triggerUOM.bind(this.staticService));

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

  public getAllUsers = (): Observable<User[]> => this.getList('auth/users');
  public getRoles = (): Observable<Role[]> => this.getList('auth/roles');
  public saveUser = (user: any): Observable<User> => this.save('auth', user);
  public deleteUser = (user: User): Observable<boolean> => this.deleteCustomBody('auth', user);
  
  public changePassword = (user: UserDTO): Observable<User> => {
    const url: string = HttpService.prepareURL(`/api/auth/changePassword`);
    const headers = new HttpHeaders().set('Content-Type', 'application/json');
    return this.http.put<User>(url, JSON.stringify(user), {headers});
  }

  /* *** ********************************** *** */
  /* *** ********* SYSTEM SETTINGS ******** *** */
  /* *** ********************************** *** */

  public getSystemSettings = (): Observable<SystemSettings> => this.getWithCache('system', this.staticService.SystemSettings, this.staticService.getSystemSettings.bind(this.staticService), this.staticService.setSystemSettings.bind(this.staticService), this.staticService.triggerSystemSettings.bind(this.staticService));
  public getWorkers = (): Observable<Worker[]> => this.getList('system/workers');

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
