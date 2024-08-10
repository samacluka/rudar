import { Routes } from '@angular/router';
import { BudgetsListComponent } from './components/budgets/list/budgets-list.component';
import { BudgetCreateEditComponent } from './components/budgets/create_edit/budget-create-edit.component';
import { PromptsComponent } from './components/prompts/prompts.component';
import { ReportsListComponent } from './components/reports/list/reports-list/reports-list.component';
import { ReportResultsComponent } from './components/reports/results/report-results/report-results.component';
import { StaticsComponent } from './components/statics/statics.component';

export const routes: Routes = [
    { path: '', redirectTo: '/reports', pathMatch: 'full' },
    { path: 'reports', component: ReportsListComponent, title: `Mine - Reports` },
    { path: 'reports/:id', component: ReportResultsComponent, title: `Mine - Report` },
    { path: 'prompts', component: PromptsComponent, title: `Mine - Prompts` },
    { path: 'budgets', component: BudgetsListComponent, title: `Mine - Budget List` },
    { path: 'budgets/create', component: BudgetCreateEditComponent, title: 'Mine - Budget Create'},
    { path: 'budgets/:id', component: BudgetCreateEditComponent, title: 'Mine - Budget Edit'},
    { path: 'statics', component: StaticsComponent, title: 'Mine - Statics'}
];
