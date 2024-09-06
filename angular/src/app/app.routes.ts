import { Routes } from '@angular/router';
import { PromptsComponent } from './components/prompts/prompts.component';
import { ReportsListComponent } from './components/reports/list/reports-list/reports-list.component';
import { ReportResultsComponent } from './components/reports/results/report-results/report-results.component';
import { UnitsComponent } from './components/statics/units/units.component';
import { MathComponent } from './components/math/math.component';
import { isDirtyGuard } from './guards/is-dirty.guard';

export const routes: Routes = [
    { path: '', redirectTo: '/reports', pathMatch: 'full' },
    { path: 'reports', component: ReportsListComponent, title: `Mine - Reports` },
    { path: 'reports/:id', component: ReportResultsComponent, title: `Mine - Report` },
    { path: 'prompts', component: PromptsComponent, title: `Mine - Prompts`, canDeactivate: [isDirtyGuard] },
    { path: 'math', component: MathComponent, title: 'Mine - Math', canDeactivate: [isDirtyGuard] },
    { path: 'units', component: UnitsComponent, title: 'Mine - Units', canDeactivate: [isDirtyGuard] }
];
