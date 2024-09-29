// ANGULAR CORE
import { NgModule } from '@angular/core';
import { RouterModule } from '@angular/router';
import { HttpClientModule } from "@angular/common/http";

// APP SERVICES
import { HttpService } from './services/http.service';
import { StaticService } from './services/static.service';
import { LsService } from './services/ls.service';
import { AuthService } from './services/auth.service';

@NgModule({
    declarations: [
    ],
    imports: [
        // ANGULAR CORE
        HttpClientModule,
        RouterModule
    ],
    providers: [
        // APP SERVICES
        HttpService,
        StaticService,
        LsService,
        AuthService
    ]
  })
  export class AppModule { }