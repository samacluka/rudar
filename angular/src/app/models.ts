import { FilterModel } from 'ag-grid-community';

export interface Answer {
    id: number,
    reportId: number,
    promptId: number,
    answer: string,
    verified: boolean
}

export interface Block {
    id: number,
    pageNumber: number,
    text: string,
    hasEmbedding: boolean
}

export interface PromptGroup {
    id: number,
    name: string,
    orderNumber: number
}

export interface Prompt {
    id: number,
    name: string,
    promptGroupId: number,
    text: string,
    orderNumber: number,
    parameterIds: number[],
    updatable: boolean
}

export interface Report {
    id: number,
    name: string,
    notes: string,
    hasBlocks: boolean,
    hasEmbeddings: boolean,

    blocks: Block[],
    similarities: Similarity[],
    answers: Answer[],
    reportParameters: Map<number, ReportParameter>,
    evaluations: Map<number, Evaluation>
}

export interface Similarity {
    id: number,
    reportId: number,
    blockId: number,
    promptId: number,
    relatedness: number,
    report: Report,
    block: Block,
    prompt: Prompt,
}

export interface ListResponse<T> {
    listData: T[],
    totalRows: number
}

export interface Dimension {
    id: number,
    name: string
}

export interface UOM {
    id: number,
    name: string,
    symbol: string,
    dimensionId: number,
    dimension: Dimension
}

export interface MathData {
    dataTypes: DataType[],
    constants: Constant[],
    parameters: Parameter[],
    expressions: Expression[]
}

export interface DataType {
    id: number,
    name: string
}

export interface Evaluation {
    id: number,
    reportId: number,
    expressionId: number,
    dataTypeId: number,
    dateValue: Date,
    stringValue: string,
    numberValue: number,
    booleanValue: boolean,
    verified: boolean,
    errorNotes: String,
    orderNumber: number
}

export interface ReportParameter {
    id: number,
    reportId: number,
    parameterId: number,
    promptId: number,
    errorNotes: string,
    verified: boolean,
    dateValue: Date,
    stringValue: string,
    numberValue: number,
    booleanValue: boolean
}

export interface Expression {
    id: number,
    deletedAt: Date,
    variableName: string,
    displayName: string,
    shortDescription: string,
    expression: string,
    dataTypeId: number,
    uomId: number,
    orderNumber: number,
    updatable: boolean
}

export interface Parameter {
    id: number,
    deletedAt: Date,
    variableName: string,
    displayName: string,
    shortDescription: string,
    dataTypeId: number,
    promptId: number,
    uomId: number,
    dimensionId: number,
    orderNumber: number,
    updatable: boolean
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

export interface Conversion {
    id: number,
    fromUomId: number,
    toUomId: number,
    expression: string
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
    favourite: boolean;
}

export interface Role {
    id: number,
    name: string
}

export interface User {
    id: number,
    firstName: String,
    lastName: String,
    userName: String,
    role: Role
}

export interface UserDTO extends User {
    passwordHash: string
}

export interface SystemSettings {
    isDiskEnabled: boolean,

    domain: string,

    missionControlSubDomain: string,
    superSetSubDomain: string,
    rabbitMQSubDomain: string,

    missionControlPort: string,
    superSetPort: string,
    rabbitMQPort: string
}

export interface Batch {
    id: number,
    name: string,
    requestJson: string,
    startStepId: number,
    endStepId: number
}

export interface RunBatchRequest {
    name: string;
    reportIds: number[];
    promptIds: number[];
    listQuery: ListQuery;
    startStepId: number;
    endStepId: number;
    workerName: string;
}

export interface Task {
    id: number,
    batchId: number, 
    reportId: number, 
    lastCompletedStepId: number, 
    taskStatusId: number, 
    reviewed: boolean,
    errorNotes: string,
    processingMilliseconds: number,
    processingCost: number,
    properties: Map<string, any>
}

export interface Step {
    id: number,
    name: string,
    iconName: string,
    orderNumber: number
}

export interface BatchOverviewResponse {
    batch: Batch,
    prompts: Prompt[],
    failed: number,
    cancelled: number,
    completed: number,
    remaining: number,
    total: number,
    tasks: ListResponse<Task>
}

export interface Worker {
    name: string,
    presentationName: string,
    active: boolean,
    allowedSteps: { [key: number]: boolean }
}

// ENUM

export enum DATA_TYPE {
    STRING = 1,
    DATE = 2,
    NUMBER = 3,
    BOOLEAN = 4
}

export enum ROLE {
    ADMIN = 1,
    STANDARD = 2
}

export enum STEP {
    REPORT_DISSECTION = 1,
    EMBEDDING_GENERATION = 2,
    ANSWERS_EXTRACTION = 3,
    EXPRESSION_EVALUATION = 4
}

export enum TASK_STATUS {
    QUEUED = 1,
    EXECUTING = 2,
    COMPLETED = 3,
    CANCELLED = 4,
    CRITICAL_FAILURE = 5,
    GENERAL_FAILURE = 6
}