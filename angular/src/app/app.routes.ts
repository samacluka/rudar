import { Routes } from '@angular/router';
import { PromptsComponent } from './components/prompts/prompts.component';
import { ReportsListComponent } from './components/reports/list/reports-list/reports-list.component';
import { ReportResultsComponent } from './components/reports/results/report-results/report-results.component';
import { UnitsComponent } from './components/statics/units/units.component';
import { MathComponent } from './components/math/math.component';
import { isDirtyGuard } from './guards/is-dirty.guard';
import { authGuard } from './guards/auth.guard';
import { LoginComponent } from './components/login/login.component';
import { BatchesListComponent } from './components/batches/batches-list/batches-list.component';
import { BatchesOverviewComponent } from './components/batches/batches-overview/batches-overview.component';

export const routes: Routes = [
    { path: 'login', component: LoginComponent, title: `Mission Control - Login`, canActivate:[authGuard] },
    { path: 'reports', component: ReportsListComponent, title: `Mission Control - Reports`, canActivate:[authGuard] },
    { path: 'reports/:id', component: ReportResultsComponent, title: `Mission Control - Report`, canActivate:[authGuard] },
    { path: 'batches', component: BatchesListComponent, title: `Mission Control - Batches`, canActivate:[authGuard] },
    { path: 'batches/:id', component: BatchesOverviewComponent, title: `Mission Control - Batch Overview`, canActivate:[authGuard] },
    { path: 'prompts', component: PromptsComponent, title: `Mission Control - Prompts`, canActivate:[authGuard], canDeactivate: [isDirtyGuard] },
    { path: 'math', component: MathComponent, title: 'Mission Control - Math', canActivate:[authGuard], canDeactivate: [isDirtyGuard] },
    { path: 'units', component: UnitsComponent, title: 'Mission Control - Units', canActivate:[authGuard], canDeactivate: [isDirtyGuard] },
    { path: '**', redirectTo: '/login' }
];
