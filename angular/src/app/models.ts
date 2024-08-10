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
    orderNum: number
}

export interface Report {
    id: number,
    name: string,
    blocks: Block[],
    similarities: Similarity[]
    answers: Answer[]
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