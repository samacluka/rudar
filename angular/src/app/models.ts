import { FilterModel } from 'ag-grid-community';

export interface Budget {
    id: number,
    title: string,
    total: number,
    locationId: number,
    isTemplate: boolean,

    // non-persistent fields
    lines: Array<BudgetLine>,
    location: Location
}

export interface BudgetLine {
    id: number,
    budgetId: number,
    parentId: number,
    title: string,
    rate: number,
    quantity: number,
    lineTotal: number,
    notes: string,
    lineNum: number,

    // non-persistent
    children: Array<BudgetLine>
}

export interface Currency {
    id: number,
    abbreviation: string,
    name: string,
    precision: number
}

export interface Location {
    id: number,
    name: string,
    currencyId: number
}

export interface StaticData {
    locations: Array<Location>,
    currencies: Array<Currency>,
    uoms: Array<UOM>
}

export interface Answer {
    id: number,
    prompId: number,
    promptText: string,
    answer: string,
    prompt: Prompt
}

export interface Block {
    id: number,
    pageNum: number,
    text: string,
    hash: string
}

export interface Prompt {
    id: number,
    searchPrompt: string,
    llmPrompt: string,
    llmOutputFormat: string,
    orderNum: number,
    parameterIds: number[]
}

export interface Report {
    id: number,
    name: string,
    blocks: Block[],
    similarities: Similarity[],
    answers: Answer[],
    reportParameters: Map<number, ReportParameter>,
    evaluations: Map<number, Evaluation>
}

export interface Similarity {
    id: number,
    block: Block,
    prompt: Prompt,
    promptId: string,
    promptText: string,
    hash: string,
    relatedness: number
}

export interface ReportListResponse {
    reports: Report[],
    totalNumReports: number
}

export interface UOM {
    id: number,
    name: string,
    abbreviation: string,
    description: string
}

export interface MathData {
    functions: MathFunction[],
    dataTypes: DataType[],
    constants: Constant[],
    parameters: Parameter[],
    expressions: Expression[]
}

export interface MathFunction {
    name: string,
    numArgs: number
}

export interface DataType {
    id: number,
    name: string,
    abbreviation: string,
    description: string
}

export interface Evaluation {
    id: number,
    reportId: number,
    expressionId: number,
    variableName: string,
    displayName: String,
    expression: String,
    value: number,
    uomId: number,
    notes: String,
    orderNumber: number
}

export interface ReportParameter {
    id: number,
    reportId: number,
    parameterId: number,
    dataTypeId: number,
    uomId: number,
    variableName: string,
    displayName: string,
    dateValue: Date,
    stringValue: string,
    numberValue: number,
    booleanValue: boolean
}

export enum DATA_TYPE {
    STRING = 1,
    DATE = 2,
    NUMBER = 3,
    BOOLEAN = 4
}

export interface Expression {
    id: number,
    variableName: string,
    displayName: string,
    expression: string,
    uomId: number,
    orderNumber: number
}

export interface Parameter {
    id: number,
    variableName: string,
    displayName: string,
    dataTypeId: number,
    uomId: number
}

export interface Constant {
    id: number,
    variableName: string,
    displayName: string,
    value: number,
    uomId: number,
    orderNumber: number
}

export interface AgSortModel {
    colId: string,
    sort: string
}

export interface ReportListRequest {
    filterModels: FilterModel,
    sortModels: AgSortModel[],
    offset: number,
    limit: number
}

export interface Filter {
    id: number;
    name: string;
    request: ReportListRequest;
    hash: string;
    favourite: boolean;
}