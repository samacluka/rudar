import { Routes } from '@angular/router';
import { BudgetsListComponent } from './components/budgets/list/budgets-list.component';
import { BudgetCreateEditComponent } from './components/budgets/create_edit/budget-create-edit.component';
import { PromptsComponent } from './components/prompts/prompts.component';
import { ReportsListComponent } from './components/reports/list/reports-list/reports-list.component';
import { ReportResultsComponent } from './components/reports/results/report-results/report-results.component';
import { LocationListComponent } from './components/statics/location/location-list/location-list.component';
import { UomListComponent } from './components/statics/uom/uom-list/uom-list.component';
import { CurrencyListComponent } from './components/statics/currency/currency-list/currency-list.component';
import { MathComponent } from './components/math/math.component';

export const routes: Routes = [
    { path: '', redirectTo: '/reports', pathMatch: 'full' },
    { path: 'reports', component: ReportsListComponent, title: `Mine - Reports` },
    { path: 'reports/:id', component: ReportResultsComponent, title: `Mine - Report` },
    { path: 'prompts', component: PromptsComponent, title: `Mine - Prompts` },
    { path: 'budgets', component: BudgetsListComponent, title: `Mine - Budget List` },
    { path: 'budgets/create', component: BudgetCreateEditComponent, title: 'Mine - Budget Create'},
    { path: 'budgets/:id', component: BudgetCreateEditComponent, title: 'Mine - Budget Edit'},
    { path: 'math', component: MathComponent, title: 'Mine - Math'},
    { path: 'locations', component: LocationListComponent, title: 'Mine - Locations'},
    { path: 'uoms', component: UomListComponent, title: 'Mine - UOMs'},
    { path: 'currencies', component: CurrencyListComponent, title: 'Mine - Currencies'}
];
