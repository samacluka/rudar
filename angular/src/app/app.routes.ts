import { Routes } from '@angular/router';
import { PromptsComponent } from './components/prompts/prompts.component';
import { ReportsListComponent } from './components/reports/list/reports-list/reports-list.component';
import { ReportResultsComponent } from './components/reports/results/report-results/report-results.component';
import { UomsComponent } from './components/statics/uoms/uoms.component';
import { MathComponent } from './components/math/math.component';

export const routes: Routes = [
    { path: '', redirectTo: '/reports', pathMatch: 'full' },
    { path: 'reports', component: ReportsListComponent, title: `Mine - Reports` },
    { path: 'reports/:id', component: ReportResultsComponent, title: `Mine - Report` },
    { path: 'prompts', component: PromptsComponent, title: `Mine - Prompts` },
    { path: 'math', component: MathComponent, title: 'Mine - Math'},
    { path: 'units', component: UomsComponent, title: 'Mine - Units'}
];
