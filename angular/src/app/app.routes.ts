import { Routes } from '@angular/router';
import { PromptsComponent } from './components/prompts/prompts.component';
import { ReportsListComponent } from './components/reports/list/reports-list/reports-list.component';
import { ReportResultsComponent } from './components/reports/results/report-results/report-results.component';
import { UnitsComponent } from './components/statics/units/units.component';
import { MathComponent } from './components/math/math.component';
import { isDirtyGuard } from './guards/is-dirty.guard';
import { authGuard } from './guards/auth.guard';
import { LoginComponent } from './components/login/login.component';

export const routes: Routes = [
    { path: 'login', component: LoginComponent, title: `CM - Login`, canActivate:[authGuard] },
    { path: 'reports', component: ReportsListComponent, title: `CM - Reports`, canActivate:[authGuard] },
    { path: 'reports/:id', component: ReportResultsComponent, title: `CM - Report`, canActivate:[authGuard] },
    { path: 'prompts', component: PromptsComponent, title: `CM - Prompts`, canActivate:[authGuard], canDeactivate: [isDirtyGuard] },
    { path: 'math', component: MathComponent, title: 'CM - Math', canActivate:[authGuard], canDeactivate: [isDirtyGuard] },
    { path: 'units', component: UnitsComponent, title: 'CM - Units', canActivate:[authGuard], canDeactivate: [isDirtyGuard] },
    { path: '**', redirectTo: '/login' }
];
