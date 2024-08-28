import { FilterModel } from 'ag-grid-community';

export interface Answer {
    id: number,
    promptId: number,
    promptText: string,
    answer: string,
    prompt: Prompt
}

export interface Block {
    id: number,
    pageNumber: number,
    text: string,
    hash: string
}

export interface Prompt {
    id: number,
    searchPrompt: string,
    llmPrompt: string,
    orderNumber: number,
    parameters: Parameter[]
}

export interface Report {
    id: number,
    name: string,
    reportStatusId: number,
    notes: string,
    isIgnored: boolean,
    reportStatus: ReportStatus,
    blocks: Block[],
    similarities: Similarity[],
    answers: Answer[],
    reportParameters: Map<number, ReportParameter>,
    evaluations: Map<number, Evaluation>
}

export interface ReportStatus {
    id: number,
    name: string,
    description: string
}

export enum REPORT_STATUS {
    UNPROCESSED = 1,
    PROCESSING = 2,
    PROCESSED = 3,
    FAILURE = 4
}

export interface Similarity {
    id: number,
    reportId: number,
    blockId: number,
    promptId: number,
    promptText: string,
    hash: string,
    relatedness: number,
    report: Report,
    block: Block,
    prompt: Prompt,
}

export interface ReportListResponse {
    reports: Report[],
    totalNumReports: number
}

export interface Dimension {
    id: number,
    name: string,
    fromPint: boolean,
}

export interface UOM {
    id: number,
    name: string,
    pintName: string,
    symbol: string,
    pintSymbol: string,
    fromPint: boolean,
    dimensionId: number,
    dimension: Dimension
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
    notes: string,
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
    deletedAt: Date,
    variableName: string,
    displayName: string,
    shortDescription: string,
    expression: string,
    uomId: number,
    orderNumber: number
}

export interface Parameter {
    id: number,
    deletedAt: Date,
    variableName: string,
    displayName: string,
    shortDescription: string,
    dataTypeId: number,
    uomId: number,
    promptId: number,
    orderNumber: number
}

export interface Constant {
    id: number,
    variableName: string,
    displayName: string,
    shortDescription: string,
    value: number,
    uomId: number,
    orderNumber: number
}

export interface AgSortModel {
    colId: string,
    sort: string
}

export interface ListQuery {
    filterModels: FilterModel,
    sortModels: AgSortModel[],
    offset: number,
    limit: number
}

export interface Filter {
    id: number;
    name: string;
    request: ListQuery;
    hash: string;
    favourite: boolean;
}